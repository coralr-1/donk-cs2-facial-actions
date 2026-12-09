"""Recompute the original cohort and exploratory round-end extensions."""

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import pyarrow.parquet as pq

from analyze_blind_round_end import DEMO_COLUMNS, LABELS, analyze, composite, join, read_rows, round_key, unique_index
from analyze_sequence_followup import read_verified, review_sequences


def join_extension(folder, demo_path):
    source = json.loads((folder / "source_freeze.json").read_text())
    key_path = folder / "sequence_key.jsonl"
    if hashlib.sha256(key_path.read_bytes()).hexdigest() != source["sequence_key_sha256"]:
        raise ValueError("The sequence index differs from its frozen snapshot")
    sequences = read_rows(key_path, lambda row: row["sequence_id"])
    if len(sequences) != source["rounds"]:
        raise ValueError("The sequence count differs from the frozen source")
    unique_index(list(sequences.values()), round_key)
    reviews = json.loads((folder / "review_freeze.json").read_text())["files"]
    actions = read_verified(
        folder / "endpoint_reviews.jsonl", reviews["endpoint_reviews.jsonl"], lambda row: row["sequence_id"]
    )
    frames = read_verified(
        folder / "frame_reviews.jsonl", reviews["frame_reviews.jsonl"], lambda row: row["frame_id"]
    )
    frame_ids = {
        row["frame_id"] for seq in sequences.values() for phase in ("before", "after") for row in seq[phase]
    }
    if actions.keys() != sequences.keys() or frame_ids != frames.keys() or len(frame_ids) != source["frames"]:
        raise ValueError("The frozen annotations do not cover all sequences and frames")
    if any(not identifier.startswith(row["sequence_id"] + "_") for identifier, row in frames.items()):
        raise ValueError("Frame assigned to the wrong sequence")
    maps = sorted({row["map_uid"] for row in sequences.values()})
    demo_rows = pq.read_table(
        demo_path, columns=list(DEMO_COLUMNS), filters=[("map_uid", "in", maps)]
    ).to_pylist()
    demo = unique_index(demo_rows, round_key)
    groups = defaultdict(list)
    for seq_id, k in sequences.items():
        review = actions[seq_id]
        row = demo[round_key(k)]
        if row["survived"] != 1 or row["won"] not in (0, 1) or str(row["match_id"]) != k["match_id"]:
            raise ValueError(f"Unexpected Demo context for {seq_id}")
        old = [row["score_for_before"], row["score_against_before"]]
        new = [old[0] + row["won"], old[1] + 1 - row["won"]]
        basis = k["settlement_basis"]
        if k["score_before_observed"] != old or basis not in ("numeric_score", "winner_graphic"):
            raise ValueError(f"Unexpected settlement evidence for {seq_id}")
        if basis == "numeric_score" and k["score_after_observed"] != new:
            raise ValueError(f"Observed score differs from Demo for {seq_id}")
        lo, hi = (entry["time_s"] for entry in k["settlement_bounds"])
        before, after = k["before"], k["after"]
        for phase in (before, after):
            if len(phase) != 5 or any(not .07 <= y["time_s"] - x["time_s"] <= .10 for x, y in zip(phase, phase[1:])):
                raise ValueError(f"Non-consecutive samples within sequence {seq_id}")
        left, right = before[-1]["time_s"], after[0]["time_s"]
        midpoint = (lo + hi) / 2
        if not left <= lo < hi <= right or hi - lo > 1 or max(midpoint - left, right - midpoint) > 2:
            raise ValueError(f"Invalid phase or window for {seq_id}")
        head, mouth = review["head_change"], review["mouth_change"]
        if not {head, mouth} <= LABELS:
            raise ValueError(f"Invalid change label for {seq_id}")
        groups[k["set_id"]].append({
            "sequence_id": seq_id, "set_id": k["set_id"], "match_id": k["match_id"], "map_uid": k["map_uid"],
            "real_round": k["real_round"], "settlement_basis": basis,
            "before_frame_id": before[-1]["frame_id"], "after_frame_id": after[0]["frame_id"],
            "before_vod_s": left, "after_vod_s": right,
            "masked_sha256": {"A": before[-1]["masked_sha256"], "B": after[0]["masked_sha256"]},
            **review, "any_change": composite(head, mouth), "demo": row,
        })
    for name, rows in groups.items():
        if len(rows) == 1 and name.startswith("pending_"):
            rows[0]["pair_type"] = "pending"
            continue
        if len(rows) != 2 or {row["demo"]["won"] for row in rows} != {0, 1} or len({row["map_uid"] for row in rows}) != 1:
            raise ValueError(f"Incomplete or inconsistent matched control {name}")
        strata = {(row["demo"]["half"], row["demo"]["side"]) for row in rows}
        pair_type = "same_half" if len(strata) == 1 else "cross_half"
        for row in rows:
            row["pair_type"] = pair_type
    return sorted((row for rows in groups.values() for row in rows), key=lambda row: row["sequence_id"])


def run(folder, prior, continuous, demo):
    baseline = join(prior, demo)
    baseline_keys = {round_key(row) for row in baseline}
    previous_groups = review_sequences(continuous, demo)
    for rows in previous_groups.values():
        if all(row["window_limit_s"] == 2 for row in rows):
            baseline.extend(row for row in rows if round_key(row) not in baseline_keys)
    new = join_extension(folder, demo)
    key_set = {round_key(row) for row in baseline}
    strict_sets = {
        row["set_id"] for row in new if row["pair_type"] == "same_half"
    } - {
        row["set_id"] for row in new if row["settlement_basis"] != "numeric_score"
    }
    strict = [row for row in new if row["set_id"] in strict_sets and round_key(row) not in key_set]
    fallback = [row for row in new if row["pair_type"] == "cross_half" and round_key(row) not in key_set]
    pending = [row for row in new if row["pair_type"] == "pending"]
    experiment = {
        "prior_rounds": len(baseline), "new_same_half_rounds": len(strict), "new_cross_half_rounds": len(fallback),
        "pending_rounds": len(pending), "same_half_extension": analyze(baseline + strict),
        "cross_half_sensitivity": analyze(baseline + strict + fallback),
    }
    (folder / "results.json").write_text(json.dumps(experiment, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    (folder / "joined_rounds.jsonl").write_text("".join(
        json.dumps({**row, "in_prior_cohort": round_key(row) in key_set}, ensure_ascii=False, allow_nan=False) + "\n"
        for row in new
    ))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("original_experiment", type=Path)
    parser.add_argument("continuous_experiment", type=Path)
    parser.add_argument("demo", type=Path)
    args = parser.parse_args()
    run(args.experiment, args.original_experiment, args.continuous_experiment, args.demo)
