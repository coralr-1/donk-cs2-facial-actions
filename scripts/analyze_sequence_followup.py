"""Recompute round-end estimates from frozen facial sequence annotations."""

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import pyarrow.parquet as pq

from analyze_blind_round_end import DEMO_COLUMNS, LABELS, analyze, composite, join, read_rows, round_key, unique_index


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_verified(path, freeze, row_key):
    rows = read_rows(path, row_key)
    if freeze["sha256"] != digest(path) or freeze["rows"] != len(rows):
        raise ValueError(f"{path.name} differs from its frozen snapshot")
    return rows


def review_sequences(folder, demo_path):
    source_freeze = json.loads((folder / "source_freeze.json").read_text())
    source_path = folder / "sequence_key.jsonl"
    if source_freeze["sequence_key_sha256"] != digest(source_path):
        raise ValueError("The sequence key differs from the frozen source snapshot")
    key = read_rows(source_path, lambda row: row["sequence_id"])
    if source_freeze["rounds"] != len(key):
        raise ValueError("The sequence key row count differs from the freeze")
    unique_index(list(key.values()), round_key)
    freeze = json.loads((folder / "review_freeze.json").read_text())["files"]
    reviews = read_verified(
        folder / "endpoint_reviews.jsonl", freeze["endpoint_reviews.jsonl"],
        lambda row: row["sequence_id"],
    )
    frames = read_verified(
        folder / "frame_reviews.jsonl", freeze["frame_reviews.jsonl"],
        lambda row: row["frame_id"],
    )
    frame_ids = {
        row["frame_id"] for seq in key.values() for phase in ("before", "after") for row in seq[phase]
    }
    if key.keys() != reviews.keys() or frame_ids != frames.keys() or len(frame_ids) != source_freeze["frames"]:
        raise ValueError("The review does not cover the frozen set of rounds and frames")
    if any(not identifier.startswith(row["sequence_id"] + "_") for identifier, row in frames.items()):
        raise ValueError("A frame review is assigned to the wrong sequence")
    maps = sorted({row["map_uid"] for row in key.values()})
    demo = unique_index(
        pq.read_table(demo_path, columns=list(DEMO_COLUMNS), filters=[("map_uid", "in", maps)]).to_pylist(),
        round_key,
    )
    groups = defaultdict(list)
    for seq_id, k in key.items():
        review = reviews[seq_id]
        actions = review["head_change"], review["mouth_change"]
        row = demo[round_key(k)]
        if row["survived"] != 1 or row["won"] not in (0, 1) or str(row["match_id"]) != str(k["match_id"]):
            raise ValueError(f"Unexpected Demo context for sequence {seq_id}")
        if not set(actions) <= LABELS:
            raise ValueError(f"Unknown action in sequence {seq_id}")
        lo, hi = (entry["time_s"] for entry in k["settlement_bounds"])
        before, after = k["before"], k["after"]
        for phase in (before, after):
            if len(phase) != 5 or any(not .07 <= y["time_s"] - x["time_s"] <= .10 for x, y in zip(phase, phase[1:])):
                raise ValueError(f"Non-consecutive samples within sequence {seq_id}")
        left, right = before[-1]["time_s"], after[0]["time_s"]
        radius = max((lo + hi) / 2 - left, right - (lo + hi) / 2)
        if not left <= lo < hi <= right or hi - lo > 1 or radius > k["window_limit_s"]:
            raise ValueError(f"Invalid phase or window for sequence {seq_id}")
        groups[k["set_id"]].append({
            "sequence_id": seq_id, "set_id": k["set_id"], "match_id": k["match_id"], "map_uid": k["map_uid"],
            "real_round": k["real_round"], "pair_origin": k["pair_origin"],
            "window_limit_s": k["window_limit_s"], "cut_away_between_samples": k["cut_away_between_samples"],
            "before_frame_id": before[-1]["frame_id"], "after_frame_id": after[0]["frame_id"],
            "before_vod_s": left, "after_vod_s": right,
            "masked_sha256": {"A": before[-1]["masked_sha256"], "B": after[0]["masked_sha256"]},
            **review, "any_change": composite(*actions), "demo": row,
        })
    for set_id, rows in groups.items():
        if len(rows) != 2 or {row["demo"]["won"] for row in rows} != {0, 1}:
            raise ValueError(f"Missing opposite-outcome round in {set_id}")
        if any(len({row["demo"][field] for row in rows}) != 1 for field in ("map_uid", "half", "side")):
            raise ValueError(f"Map, half or side mismatch in {set_id}")
    return groups


def run(folder, prior_folder, demo):
    primary = join(prior_folder, demo)
    primary_keys = {round_key(row) for row in primary}
    groups = review_sequences(folder, demo)
    rows = [row for group in groups.values() for row in group]
    tight_groups = {
        key: group for key, group in groups.items() if all(row["window_limit_s"] == 2 for row in group)
    }
    tight = [row for group in tight_groups.values() for row in group]
    additions = [row for row in tight if round_key(row) not in primary_keys]
    paired_report = analyze(rows)
    tight_report = analyze(tight)
    expanded_report = analyze(primary + additions)
    for report, matches in ((paired_report, groups), (tight_report, tight_groups)):
        report["pairs"] = len(matches)
    expanded_report["prior_rounds"] = len(primary)
    expanded_report["added_rounds"] = len(additions)
    expanded_report["added_sequence_ids"] = sorted(row["sequence_id"] for row in additions)
    expanded_report["overlaps_retained_from_original"] = len(tight) - len(additions)
    (folder / "results.json").write_text(json.dumps({
        "same_half_matched_up_to_3s": paired_report,
        "same_half_matched_up_to_2s": tight_report,
        "expanded_prior_sensitivity_up_to_2s": expanded_report,
    }, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    (folder / "joined_rounds.jsonl").write_text("".join(
        json.dumps({**row, "in_original_82": round_key(row) in primary_keys}, ensure_ascii=False, allow_nan=False) + "\n"
        for row in sorted(rows, key=lambda row: row["sequence_id"])
    ))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("prior_experiment", type=Path)
    parser.add_argument("demo", type=Path)
    args = parser.parse_args()
    run(args.experiment, args.prior_experiment, args.demo)
