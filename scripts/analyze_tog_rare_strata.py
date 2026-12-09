"""Audit rare-strata capture and compare fixed equal-duration facecam windows."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

import numpy as np

from analyze_sequence_followup import digest
from analyze_tog_benchmark import feature_matrix, read_jsonl, classification_metrics
from prepare_tog_benchmark import image_features, open_endpoints, write_jsonl
from prepare_tog_capture_controls import gray, residuals
from prepare_tog_external import composite


def load_unique(folder, filename, key):
    rows = read_jsonl(folder / filename)
    indexed = {row[key]: row for row in rows}
    if len(indexed) != len(rows):
        raise ValueError(f"{filename} contains duplicate {key}")
    return indexed


def derive(folder, seqs, frames, labels, queue):
    for frame in frames.values():
        for sub, suffix, field in (
            ("stills", ".jpg", "raw_sha256"), ("masked_frames", ".png", "masked_sha256")
        ):
            if digest(folder / sub / (frame["frame_id"] + suffix)) != frame[field]:
                raise ValueError(f"Image hash changed for {frame['frame_id']}")
    packed = []
    for sid, row in seqs.items():
        demo, label = queue[row["window_id"]], labels[sid]
        if any(demo[f] != row[f] for f in ("map_uid", "match_id", "real_round", "half", "side", "score_before")):
            raise ValueError(f"Mismatched round key {sid}")
        if len(row["before"]) != 5 or len(row["after"]) != 5:
            raise ValueError(f"Missing primary strip frames for {sid}")
        ids = row["before"][-1], row["after"][0]
        if any(frames[k]["sequence_id"] != sid for k in ids):
            raise ValueError(f"Mismatched images {sid}")
        gap = frames[ids[1]]["time_s"] - frames[ids[0]]["time_s"]
        if not 0 < gap <= .5 or round(gap, 6) != row["endpoint_gap_s"]:
            raise ValueError(f"Mismatched endpoints {sid}")
        images = open_endpoints(folder, {
            "observation_id": sid, "masked_files": [f"masked_frames/{k}.png" for k in ids],
            "masked_sha256": [frames[k]["masked_sha256"] for k in ids],
        })
        x0, y0, x1, y1 = row["head_crop_xyxy"]
        packed.append({
            **{name: row[name] for name in ("sequence_id", "match_id", "map_uid", "real_round", "half", "side", "cohort")},
            **{name: demo[name] for name in ("won", "survived")},
            "min_source_px": min(x1 - x0, y1 - y0), "time_gap_s": round(gap, 6),
            "head_change": label["head_change"], "mouth_change": label["mouth_change"], "any_change": composite(label),
            **{name: float(value) for name, value in image_features(images).items()},
            **residuals(*map(gray, images)),
        })
    write_jsonl(folder / "external_rounds.jsonl", packed)


def paired_time_windows(folder, frames):
    keys = load_unique(folder, "window_key.jsonl", "review_id")
    reviews = load_unique(folder, "window_reviews.jsonl", "review_id")
    if set(keys) != set(reviews):
        raise ValueError("Some fixed windows do not have a review")
    groups = defaultdict(dict)
    for k, row in keys.items():
        label = reviews[k]
        sid = row["sequence_id"]
        a, b = frames[row["first"]], frames[row["last"]]
        if not a["sequence_id"] == b["sequence_id"] == label["sequence_id"] == sid:
            raise ValueError("Window is attached to the wrong round")
        first, last = a["time_s"], b["time_s"]
        if (row["first_s"], row["last_s"], row["gap_s"]) != (first, last, round(last - first, 6)):
            raise ValueError("Window presentation timestamp mismatch")
        if abs(row["gap_s"] - row["target_s"]) > .05:
            raise ValueError("Window duration is outside its frozen bounds")
        groups[row["target_s"], sid][row["kind"]] = {
            **row, "head_change": label["head_change"], "mouth_change": label["mouth_change"],
            "any_change": composite(label),
        }
    results = defaultdict(list)
    for (target, seq), pair in sorted(groups.items()):
        event, reference = pair["settlement"], pair["non_settlement"]
        if abs(event["gap_s"] - reference["gap_s"]) > .035 or reference["last_s"] >= event["first_s"] - 1:
            raise ValueError("Equal-duration reference is unbalanced or too close to settlement")
        results[str(target)].append({"sequence_id": seq, **pair})
    return {
        gap: {"complete_camera_pairs": len(rounds), "rounds": rounds,
              "counts": {measure: {kind: dict(Counter(r[kind][measure] for r in rounds)) for kind in (
                  "settlement", "non_settlement")} for measure in ("any_change", "head_change", "mouth_change")}}
        for gap, rounds in results.items()
    }


def score_new(rows, old_model):
    calibration = json.loads(old_model.read_text())
    prior = set(calibration["excluded_series"])
    if any(row["match_id"] in prior for row in rows):
        raise ValueError("Development series in new validation")
    predictions = []
    for row in rows:
        prob = {}
        for name, model in calibration["models"].items():
            x = feature_matrix([row], model["fields"])[0]
            x = np.where(np.isnan(x), model["fill"], x)
            z = (x - model["mean"]) / model["scale"]
            v = z @ model["coef"] + model["intercept"]
            prob[name] = float(1 / (1 + np.exp(-np.clip(v, -700, 700))))
        predictions.append({k: row[k] for k in ("sequence_id", "match_id", "cohort", "any_change")} | prob)
    test = [r for r in predictions if r["cohort"] == "locked_eligibility" and r["any_change"] != "unreadable"]
    target = np.array([r["any_change"] == "changed" for r in test], dtype=int)
    sortable = 0 < target.sum() < len(test)
    metrics = {}
    if sortable:
        for name in calibration["models"]:
            probabilities = np.array([r[name] for r in test])
            metrics[name] = {k: float(v[0]) for k, v in classification_metrics(
                target, probabilities, np.ones(len(test))
            ).items()}
    report = {"frozen_model_sha256": digest(old_model), "readable_rounds": len(test),
              "positive_rounds": int(target.sum()), "series": len({r["match_id"] for r in test}),
              "rank_metrics_status": "descriptive_metrics" if sortable else "both_classes_required_for_ranking",
              "metrics": metrics}
    return report, predictions


def run(folder, frozen_models, with_frames):
    for filename, hash_value in json.loads((folder / "source_freeze.json").read_text()).items():
        if digest(folder / filename) != hash_value:
            raise ValueError(f"{filename} has changed")
    old_queue = load_unique(folder, "frozen_queue.jsonl", "window_id")
    new_queue = load_unique(folder, "contemporary_frozen_queue.jsonl", "window_id")
    for filename, manifest in (
        ("frozen_queue.jsonl", "queue_freeze.json"),
        ("contemporary_frozen_queue.jsonl", "contemporary_queue_freeze.json"),
    ):
        if digest(folder / filename) != json.loads((folder / manifest).read_text())["sha256"]:
            raise ValueError(f"{filename} has changed")
    queue = old_queue | new_queue
    if len(queue) != len(old_queue) + len(new_queue):
        raise ValueError("Queue overlap")
    seqs = load_unique(folder, "sequence_key.jsonl", "sequence_id")
    frames = load_unique(folder, "frame_key.jsonl", "frame_id")
    frame_reviews = load_unique(folder, "frame_reviews.jsonl", "frame_id")
    labels = load_unique(folder, "endpoint_reviews.jsonl", "sequence_id")
    if set(frame_reviews) != set(frames) or set(labels) != set(seqs):
        raise ValueError("Missing or orphaned image labels")
    audit = load_unique(folder, "capture_audit.jsonl", "window_id")
    if set(audit) != set(queue):
        raise ValueError("Incomplete capture audit")
    if with_frames:
        derive(folder, seqs, frames, labels, queue)
    rows = read_jsonl(folder / "external_rounds.jsonl")
    report, predictions = score_new(rows, frozen_models)
    write_jsonl(folder / "predictions.jsonl", predictions)
    paired = defaultdict(Counter)
    for r in rows:
        if r["survived"]:
            paired[tuple(r[k] for k in ("match_id", "map_uid", "half", "side"))][bool(r["won"])] += 1
    roles = sorted({role for q in queue.values() for role in q["role"]})
    status = {
        role: dict(Counter(audit[key]["status"] for key, q in queue.items() if role in q["role"]))
        for role in roles
    }
    result = {
        "capture": {
            "queued_rounds": len({(q["map_uid"], q["real_round"]) for q in queue.values()}),
            "queued_series": len({q["match_id"] for q in queue.values()}),
            "decode_windows": sum(len(a["decodes"]) for a in audit.values()),
            "unique_source_images": len({r["raw_sha256"] for r in frames.values()}),
            "primary_images": sum(len(s["before"]) + len(s["after"]) for s in seqs.values()),
            "accepted": len(rows), "statuses": dict(Counter(a["status"] for a in audit.values())), "by_role": status,
            "complete_survivor_pairs": sum(min(c[False], c[True]) for c in paired.values()),
        },
        "nearest_endpoint_counts": {m: dict(Counter(r[m] for r in rows)) for m in (
            "head_change", "mouth_change", "any_change")},
        "equal_duration_results": paired_time_windows(folder, frames),
        "external_validation": report,
    }
    (folder / "results.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("frozen_models", type=Path)
    p.add_argument("--with-frames", action="store_true")
    args = p.parse_args()
    run(**vars(args))
