"""Join frozen face-action labels to Demo results and bootstrap series."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

MEASURES = ("any_change", "head_change", "mouth_change")
LABELS = {"changed", "no_clear_change", "unreadable"}
OUTCOMES = ("won", "lost")
DEMO_COLUMNS = (
    "map_uid", "real_round", "match_id", "won", "opponent", "half", "side",
    "survived", "kills", "deaths", "score_for_before", "score_against_before",
    "signed_round_streak_before", "facing_map_point_before",
)
DRAWS = 20_000
SEED = 2026120909


def read_rows(path, key):
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    return unique_index(rows, key)


def unique_index(rows, key):
    index = {key(row): row for row in rows}
    if len(index) != len(rows):
        raise ValueError("Duplicate key in input")
    return index


def round_key(row):
    return row["map_uid"], row["real_round"]


def composite(head, mouth):
    if "changed" in (head, mouth):
        return "changed"
    if "unreadable" in (head, mouth):
        return "unreadable"
    return "no_clear_change"


def join(folder, demo_path):
    labels_path = folder / "blind_reviews.jsonl"
    freeze = json.loads((folder / "review_freeze.json").read_text())
    if freeze["sha256"] != hashlib.sha256(labels_path.read_bytes()).hexdigest():
        raise ValueError("Blind review does not match the pre-join freeze")
    labels = read_rows(labels_path, lambda row: row["pair_id"])
    pairs = read_rows(folder / "pair_key.jsonl", lambda row: row["pair_id"])
    if pairs.keys() != labels.keys() or len(pairs) != freeze["rounds"]:
        raise ValueError("The pair key and the frozen reviews cover different pairs")
    unique_index(list(pairs.values()), round_key)
    selected_maps = sorted({row["map_uid"] for row in pairs.values()})
    demo_rows = pq.read_table(
        demo_path, columns=list(DEMO_COLUMNS), filters=[("map_uid", "in", selected_maps)]
    ).to_pylist()
    demo = unique_index(demo_rows, round_key)
    joined = []
    for pair_id, pair in sorted(pairs.items()):
        review = labels[pair_id]
        actions = review["head_change"], review["mouth_change"]
        row = demo[round_key(pair)]
        if row["won"] not in (0, 1) or str(row["match_id"]) != str(pair["match_id"]):
            raise ValueError(f"Unknown or inconsistent Demo outcome for {pair_id}")
        if not set(actions) <= LABELS:
            raise ValueError(f"Unknown action label for {pair_id}")
        if not pair["before_vod_s"] <= pair["round_end_lower_vod_s"] < pair["round_end_upper_vod_s"] <= pair["after_vod_s"]:
            raise ValueError(f"Invalid frame order for {pair_id}")
        joined.append({
            **pair, **review, "any_change": composite(*actions), "demo": row,
        })
    return joined


def interval(samples):
    valid = samples[np.isfinite(samples)]
    if not valid.size:
        raise ValueError("No bootstrap resamples had a valid denominator")
    return [float(v) for v in np.quantile(valid, (0.025, 0.975))]


def analyze(rows):
    matches = sorted({str(row["match_id"]) for row in rows})
    match_index = {match: i for i, match in enumerate(matches)}
    draws = np.random.default_rng(SEED).multinomial(
        len(matches), np.full(len(matches), 1 / len(matches)), size=DRAWS
    )
    estimates = {}
    for measure in MEASURES:
        cells = np.zeros((len(matches), 2, 3), dtype=np.int64)
        for row in rows:
            outcome = 1 - int(row["demo"]["won"])
            label = row[measure]
            status = ("changed", "no_clear_change", "unreadable").index(label)
            cells[match_index[str(row["match_id"])], outcome, status] += 1
        totals = cells.sum(axis=0)
        resampled = (draws @ cells.reshape(len(matches), 6)).reshape(DRAWS, 2, 3)
        denominator = resampled[:, :, :2].sum(axis=2)
        rates = np.divide(
            resampled[:, :, 0], denominator, where=denominator > 0,
            out=np.full(denominator.shape, np.nan),
        )
        estimates[measure] = {}
        for i, outcome in enumerate(OUTCOMES):
            changed, unchanged, missing = (int(value) for value in totals[i])
            evaluable = changed + unchanged
            estimates[measure][outcome] = {
                "changed": changed, "no_clear_change": unchanged, "unreadable": missing,
                "evaluable": evaluable, "total": evaluable + missing,
                "rate": changed / evaluable, "ci_95": interval(rates[:, i]),
                "series_with_evaluable_rounds": int((cells[:, i, :2].sum(axis=1) > 0).sum()),
                "series_with_changes": int((cells[:, i, 0] > 0).sum()),
            }
        estimates[measure]["lost_minus_won"] = {
            "rate": estimates[measure]["lost"]["rate"] - estimates[measure]["won"]["rate"],
            "ci_95": interval(rates[:, 1] - rates[:, 0]),
        }
    gaps = [row["after_vod_s"] - row["before_vod_s"] for row in rows]
    both_readable = {
        group: sum(
            entry["demo"]["won"] == value
            and "unreadable" not in (entry["head_change"], entry["mouth_change"])
            for entry in rows
        )
        for group, value in zip(OUTCOMES, (1, 0))
    }
    return {
        "rounds": len(rows), "series": len(matches),
        "maps": len({row["map_uid"] for row in rows}),
        "bootstrap_draws": DRAWS, "bootstrap_seed": SEED,
        "round_pair_gap_s": {
            name: round(float(value), 3)
            for name, value in zip(("min", "p25", "median", "p75", "max"), np.quantile(gaps, (0, .25, .5, .75, 1)))
        },
        "identical_masked_pairs": sum(
            row["masked_sha256"]["A"] == row["masked_sha256"]["B"] for row in rows
        ),
        "both_readable_rounds": both_readable, "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("demo", type=Path)
    args = parser.parse_args()
    rows = join(args.experiment, args.demo)
    (args.experiment / "joined_rounds.jsonl").write_text(
        "".join(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n" for row in rows)
    )
    (args.experiment / "results.json").write_text(
        json.dumps(analyze(rows), ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    main()
