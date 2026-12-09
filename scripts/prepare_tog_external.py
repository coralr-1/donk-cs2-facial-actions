"""Join new masked labels to their frozen frame and Demo records."""

import argparse
import json
from pathlib import Path

from analyze_blind_round_end import unique_index
from analyze_sequence_followup import digest
from analyze_tog_benchmark import read_jsonl
from prepare_tog_benchmark import image_features, open_endpoints, write_jsonl
from prepare_tog_capture_controls import gray, residuals


def composite(event):
    measures = (event["head_change"], event["mouth_change"])
    if "changed" in measures:
        return "changed"
    if "unreadable" in measures:
        return "unreadable"
    return "no_clear_change"


def run(folder):
    seq_path = folder / "sequence_key.jsonl"
    if digest(seq_path) != json.loads((folder / "source_freeze.json").read_text())["sequence_key_sha256"]:
        raise ValueError("Frozen endpoint keys have changed")
    for prefix in ("pgl", "blast"):
        queue = folder / f"{prefix}_frozen_queue.jsonl"
        if digest(queue) != json.loads((folder / f"{prefix}_queue_freeze.json").read_text())["sha256"]:
            raise ValueError(f"{prefix} queue has changed")
    sources = unique_index(read_jsonl(folder / "candidate_rounds.jsonl"), lambda row: row["window_id"])
    labels = unique_index(read_jsonl(folder / "endpoint_reviews.jsonl"), lambda row: row["sequence_id"])
    frame_labels = unique_index(read_jsonl(folder / "frame_reviews.jsonl"), lambda row: row["frame_id"])
    entries = []
    used_frames = set()
    for seq in read_jsonl(seq_path):
        key = seq["sequence_id"]
        demo = sources[seq["window_id"]]
        for field in ("map_uid", "match_id", "real_round", "half", "side", "score_before", "cohort"):
            if demo[field] != seq[field]:
                raise ValueError(f"Demo mismatch for {key} {field}")
        for phase in ("before", "after"):
            if len(seq[phase]) != 5:
                raise ValueError(f"{key} does not contain five frames in {phase}")
            for fr in seq[phase]:
                name = fr["frame_id"]
                if name in used_frames or key != frame_labels[name]["sequence_id"]:
                    raise ValueError(f"Frame review mismatch for {name}")
                if digest(folder / "masked_frames" / (name + ".png")) != fr["masked_sha256"]:
                    raise ValueError(f"Masked image changed for {name}")
                if digest(folder / "stills" / (name + ".jpg")) != fr["raw_sha256"]:
                    raise ValueError(f"Source image changed for {name}")
                used_frames.add(name)
        pre, post = seq["before"][-1], seq["after"][0]
        if round(post["time_s"] - pre["time_s"], 6) != seq["endpoint_gap_s"]:
            raise ValueError(f"Endpoint time mismatch for {key}")
        x0, y0, x1, y1 = seq["head_crop_xyxy"]
        hashes = [fr["masked_sha256"] for fr in (pre, post)]
        paths = [str(Path("masked_frames") / (fr["frame_id"] + ".png")) for fr in (pre, post)]
        images = open_endpoints(folder, {"masked_files": paths, "masked_sha256": hashes, "observation_id": key})
        notes = labels[key]
        entries.append({
            **{name: seq[name] for name in ("sequence_id", "window_id", "match_id", "map_uid",
                                           "real_round", "half", "side", "cohort", "opponent", "video_id")},
            **{name: demo[name] for name in ("won", "survived", "kills", "deaths", "score_before", "demo_source_url")},
            "time_gap_s": seq["endpoint_gap_s"], "min_source_px": min(x1 - x0, y1 - y0),
            "endpoint_s": [pre["time_s"], post["time_s"]], "masked_sha256": hashes,
            **{k: notes[k] for k in ("head_change", "mouth_change")}, "any_change": composite(notes),
            **{name: float(value) for name, value in image_features(images).items()},
            **residuals(*map(gray, images)),
        })
    if set(frame_labels) != used_frames or set(labels) != {row["sequence_id"] for row in entries}:
        raise ValueError("There are unused review rows")
    write_jsonl(folder / "external_rounds.jsonl", entries)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    run(parser.parse_args().folder)
