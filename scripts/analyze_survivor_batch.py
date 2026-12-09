"""Recompute the survivor control cohort and extend the previous round-end analysis."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analyze_blind_round_end import analyze, join, read_rows, round_key, unique_index
from analyze_round_end_extension import join_extension
from analyze_same_half_followup import extend_demo
from analyze_sequence_followup import review_sequences


def verify_new_time_windows(folder):
    sequences = read_rows(folder / "sequence_key.jsonl", lambda row: row["sequence_id"])
    for sequence in sequences.values():
        bounds = sequence["settlement_bounds"]
        midpoint = sum(bound["time_s"] for bound in bounds) / 2
        if any(abs(frame["time_s"] - midpoint) > 2
               for phase in ("before", "after") for frame in sequence[phase]):
            raise ValueError(f"Frame outside the two-second window: {sequence['sequence_id']}")


def run(folder, prior, continuous, cross_half_folder, first_followup, demo, additional_prior=()):
    baseline = unique_index(join(prior, demo), round_key)
    earlier_pairs = [
        row for group in review_sequences(continuous, demo).values()
        if all(row["window_limit_s"] == 2 for row in group) for row in group
    ]
    cross_half = [
        row for row in join_extension(cross_half_folder, demo)
        if row["pair_type"] == "cross_half"
    ]
    verify_new_time_windows(folder)
    with TemporaryDirectory() as temp:
        previous = []
        prior_demo = demo
        for index, followup in enumerate((first_followup, *additional_prior)):
            next_demo = Path(temp) / f"prior_{index}.parquet"
            extend_demo(prior_demo, followup, next_demo)
            previous.extend(join_extension(followup, next_demo))
            prior_demo = next_demo
        combined_demo = Path(temp) / "combined.parquet"
        extend_demo(prior_demo, folder, combined_demo)
        reviewed = join_extension(folder, combined_demo)
    if any(row["pair_type"] != "same_half" or row["settlement_basis"] != "numeric_score" for row in previous):
        raise ValueError("Unexpected strict controls in the previous follow-up")
    if any(row["pair_type"] not in ("same_half", "pending")
           or (row["pair_type"] == "same_half" and row["settlement_basis"] != "numeric_score")
           for row in reviewed):
        raise ValueError("Invalid new control or unidentified settlement")
    new_pairs = [row for row in reviewed if row["pair_type"] == "same_half"]
    matched = earlier_pairs + previous + new_pairs
    unique_index(matched, round_key)
    matched_report = analyze(matched)
    matched_report["pairs"] = len(matched) // 2

    for row in earlier_pairs + previous:
        baseline.setdefault(round_key(row), row)
    previous_count = len(baseline)
    old_keys = set(baseline)
    for row in new_pairs:
        baseline.setdefault(round_key(row), row)
    sensitivity = dict(baseline)
    for row in cross_half:
        sensitivity.setdefault(round_key(row), row)
    data = {
        "previous_expanded_rounds": previous_count,
        "new_pairs": len(new_pairs) // 2,
        "new_paired_rounds": len(new_pairs),
        "new_independent_rounds_in_expansion": len(baseline) - previous_count,
        "new_paired_frames": len(new_pairs) * 10,
        "pending_rounds": len(reviewed) - len(new_pairs),
        "pending_frames": (len(reviewed) - len(new_pairs)) * 10,
        "same_half_matched_only": matched_report,
        "expanded_same_half_sensitivity": analyze(list(baseline.values())),
        "expanded_cross_half_sensitivity": analyze(list(sensitivity.values())),
    }
    (folder / "results.json").write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    (folder / "joined_rounds.jsonl").write_text("".join(
        json.dumps({**row, "in_previous_expanded_cohort": round_key(row) in old_keys},
                   ensure_ascii=False, allow_nan=False) + "\n" for row in reviewed
    ))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("original_experiment", type=Path)
    parser.add_argument("continuous_experiment", type=Path)
    parser.add_argument("cross_half_experiment", type=Path)
    parser.add_argument("previous_followup", type=Path)
    parser.add_argument("demo", type=Path)
    parser.add_argument("--additional-prior", type=Path, action="append", default=[],
                        help="A previously verified numeric-score batch, in chronological order")
    args = parser.parse_args()
    run(args.experiment, args.original_experiment, args.continuous_experiment, args.cross_half_experiment,
        args.previous_followup, args.demo, args.additional_prior)
