"""Recompute the same-half survivor follow-up with the frozen Demo supplement."""

import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import pyarrow as pa
import pyarrow.parquet as pq

from analyze_blind_round_end import DEMO_COLUMNS, analyze, join, read_rows, round_key, unique_index
from analyze_round_end_extension import join_extension
from analyze_sequence_followup import review_sequences


def extend_demo(demo_path, folder, combined_path):
    base = pq.read_table(demo_path, columns=list(DEMO_COLUMNS))
    supplement = folder / "demo_supplement.jsonl"
    provenance = json.loads((folder / "demo_provenance.json").read_text())
    if hashlib.sha256(supplement.read_bytes()).hexdigest() != provenance["sha256"]:
        raise ValueError("The supplementary Demo rows differ from their snapshot")
    extras = list(read_rows(supplement, round_key).values())
    if any(set(row) != set(DEMO_COLUMNS) for row in extras):
        raise ValueError("Unexpected columns in the supplementary Demo rows")
    combined = pa.concat_tables([base, pa.Table.from_pylist(extras, schema=base.schema)])
    unique_index(combined.select(["map_uid", "real_round"]).to_pylist(), round_key)
    pq.write_table(combined, combined_path)


def run(folder, prior, continuous, extension, demo_path):
    baseline = {round_key(row): row for row in join(prior, demo_path)}
    matched = []
    for rows in review_sequences(continuous, demo_path).values():
        if all(row["window_limit_s"] == 2 for row in rows):
            matched.extend(rows)
            for row in rows:
                baseline.setdefault(round_key(row), row)
    previous = join_extension(extension, demo_path)
    for row in previous:
        if row["pair_type"] == "same_half" and row["settlement_basis"] == "numeric_score":
            baseline.setdefault(round_key(row), row)
    cross_half = {round_key(row): row for row in previous if row["pair_type"] == "cross_half"}
    with TemporaryDirectory() as temp:
        combined_demo = Path(temp) / "demo.parquet"
        extend_demo(demo_path, folder, combined_demo)
        new = join_extension(folder, combined_demo)
    if any(row["pair_type"] != "same_half" or row["settlement_basis"] != "numeric_score" for row in new):
        raise ValueError("Each new control must be a same-half pair with verified score updates")
    sequences = read_rows(folder / "sequence_key.jsonl", lambda row: row["sequence_id"])
    for sequence in sequences.values():
        bounds = sequence["settlement_bounds"]
        midpoint = (bounds[0]["time_s"] + bounds[1]["time_s"]) / 2
        if any(abs(frame["time_s"] - midpoint) > 2
               for phase in ("before", "after") for frame in sequence[phase]):
            raise ValueError("Each labelled frame must be within two seconds of the score update")
    new_keys = {round_key(row) for row in new}
    if new_keys & (baseline.keys() | cross_half.keys()):
        raise ValueError("New evidence reuses a round from the previous analysis")
    cohort = list(baseline.values()) + new
    matched_report = analyze(matched + new)
    matched_report["pairs"] = len(matched + new) // 2
    data = {
        "previous_rounds": len(baseline),
        "previous_cross_half_rounds": len(baseline.keys() | cross_half.keys()),
        "new_pairs": len({row["set_id"] for row in new}),
        "new_rounds": len(new),
        "new_series": len({row["match_id"] for row in new}),
        "new_frames": sum(1 for line in (folder / "frame_reviews.jsonl").read_text().splitlines() if line.strip()),
        "same_half_matched_only": matched_report,
        "expanded_same_half_sensitivity": analyze(cohort),
        "expanded_cross_half_sensitivity": analyze(cohort + [
            row for key, row in cross_half.items() if key not in baseline
        ]),
    }
    (folder / "results.json").write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    (folder / "joined_rounds.jsonl").write_text("".join(
        json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n" for row in new
    ))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("original_experiment", type=Path)
    parser.add_argument("continuous_experiment", type=Path)
    parser.add_argument("previous_extension", type=Path)
    parser.add_argument("demo", type=Path)
    args = parser.parse_args()
    run(args.experiment, args.original_experiment, args.continuous_experiment, args.previous_extension, args.demo)
