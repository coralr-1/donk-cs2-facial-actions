"""Freeze historical short-window coefficients and score new series once."""

import argparse
from collections import Counter
import json
from pathlib import Path

import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from analyze_sequence_followup import digest
from analyze_tog_benchmark import CAPTURE, FEATURES, classification_metrics, feature_matrix, read_jsonl
from prepare_tog_benchmark import write_jsonl
from prepare_tog_external import composite
from prepare_tog_capture_controls import SHORT_GAP, STABILIZED_WITH_SHIFT

TRAIN_MODELS = {
    "capture_only": CAPTURE,
    "capture_plus_legacy_image": CAPTURE + FEATURES,
    "capture_plus_stabilized": CAPTURE + STABILIZED_WITH_SHIFT,
}
LABELS = {"changed", "no_clear_change", "unreadable"}


def freeze_models(baseline, controls, output):
    paths = {
        "labels": baseline / "round_labels.jsonl",
        "legacy": baseline / "image_features.jsonl",
        "stabilized": controls / "stabilized_features.jsonl",
    }
    source = json.loads((controls / "input_manifest.json").read_text())
    for name in ("labels", "legacy"):
        path = paths[name]
        if digest(path) != source["prior_benchmark_sha256"][path.name]:
            raise ValueError(f"Changed development input {name}")
    path = paths["stabilized"]
    if digest(path) != source["reanalysis_inputs"][path.name]["sha256"]:
        raise ValueError("Changed development registration")
    historical = read_jsonl(paths["labels"])
    rows = [r for r in historical if r["expanded"] and r["time_gap_s"] <= SHORT_GAP
            and r["any_change"] in ("changed", "no_clear_change")]
    old = {r["observation_id"]: r for r in read_jsonl(paths["legacy"])}
    new = {r["observation_id"]: r for r in read_jsonl(paths["stabilized"])}
    train = [{**r, **old[r["observation_id"]], **new[r["observation_id"]]} for r in rows]
    labels = [r["any_change"] == "changed" for r in rows]
    models = {}
    for name, fields in TRAIN_MODELS.items():
        fit = make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True),
                            StandardScaler(), LogisticRegression(C=1, max_iter=1000, solver="lbfgs"))
        fit.fit(feature_matrix(train, fields), labels)
        imputer, scaler, logistic = fit.steps
        models[name] = {
            "fields": fields, "fill": imputer[1].statistics_.tolist(),
            "mean": scaler[1].mean_.tolist(), "scale": scaler[1].scale_.tolist(),
            "coef": logistic[1].coef_[0].tolist(), "intercept": float(logistic[1].intercept_[0]),
        }
    frozen = {
        "short_gap_s": SHORT_GAP, "train_rounds": len(rows), "train_positive": sum(labels),
        "excluded_series": sorted({r["match_id"] for r in historical}),
        "inputs_sha256": {name: digest(path) for name, path in paths.items()},
        "models": models,
    }
    output.write_text(json.dumps(frozen, indent=2, allow_nan=False) + "\n")


def count_results(items):
    return {measure: dict(Counter(item[measure] for item in items))
            for measure in ("any_change", "head_change", "mouth_change")}


def summarize_capture(folder, rounds):
    windows = read_jsonl(folder / "capture_audit.jsonl")
    def key(r):
        return r["map_uid"], r["real_round"]

    groups = {}
    for row in windows:
        previous = groups.get(key(row))
        rank = {"decode_unavailable": 0, "navigation_decoded_unconfirmed": 1, "navigation_retry": 1,
                "accepted": 3}.get(row["status"], 2)
        if previous is None or rank > previous[0]:
            groups[key(row)] = rank, row
    locked = [r for r in read_jsonl(folder / "candidate_rounds.jsonl") if r["cohort"] == "locked_eligibility"]
    strata = {}
    for won in (True, False):
        for survived in (True, False):
            stratum = "win" if won else "loss"
            stratum += "_alive" if survived else "_died"
            selected = [r for r in locked if bool(r["won"]) == won and bool(r["survived"]) == survived]
            strata[stratum] = {
                "queued": len(selected),
                "accepted": sum(r["cohort"] == "locked_eligibility" and bool(r["won"]) == won
                                and bool(r["survived"]) == survived for r in rounds),
            }
    return {
        "candidate_rounds": len(groups), "candidate_series": len({r["match_id"] for _, r in groups.values()}),
        "decoded_windows": sum(r["decoded_frames"] is not None for r in windows),
        "decoded_rounds": len({key(r) for r in windows if r["decoded_frames"] is not None}),
        "confirmed_ineligible": sum(rank == 2 and r["status"] in (
            "other_player", "cut_before_end", "camera_absent", "static_or_other_player"
        ) for rank, r in groups.values()),
        "eligible": len(rounds),
        "outcomes": dict(Counter("win" if r["won"] else "loss" for r in rounds)),
        "locked_strata": strata,
    }


def summarize_delay(folder):
    observations = {r["window_code"]: r for r in read_jsonl(folder / "latency_reviews.jsonl")}
    cohorts, targeted = {}, {}
    for key in read_jsonl(folder / "latency_key.jsonl"):
        if key["status"] == "available":
            label = observations[key["window_code"]]
            if key["sequence_id"] != label["sequence_id"]:
                raise ValueError(f"Latency label was attached to the wrong round: {key['window_code']}")
            collection = targeted if key.get("cohort") == "targeted_pairing" else cohorts
            collection.setdefault(str(key["target_gap_s"]), []).append(dict(label, any_change=composite(label)))
    return {
        label: {k: {"rounds": len(items), **count_results(items)} for k, items in collection.items()}
        for label, collection in (("initial_six", cohorts), ("targeted_followup", targeted))
    }


def validate(folder):
    frozen = json.loads((folder / "frozen_models.json").read_text())
    raw = read_jsonl(folder / "external_rounds.jsonl")
    keys = [(r["match_id"], r["map_uid"], r["real_round"]) for r in raw]
    if len(set(keys)) != len(keys):
        raise ValueError("Duplicate external round")
    for row in raw:
        if row["match_id"] in frozen["excluded_series"]:
            raise ValueError("Development series in external set")
        if row["any_change"] not in LABELS or not 0 < row["time_gap_s"] <= frozen["short_gap_s"]:
            raise ValueError("Invalid external label or interval")
    predictions = []
    for row in raw:
        values = {}
        for name, model in frozen["models"].items():
            x = feature_matrix([row], model["fields"])[0]
            x = np.where(np.isnan(x), model["fill"], x)
            z = (x - model["mean"]) / model["scale"]
            v = z @ model["coef"] + model["intercept"]
            values[name] = float(1 / (1 + np.exp(-np.clip(v, -700, 700))))
        predictions.append({k: row[k] for k in (
            "sequence_id", "match_id", "map_uid", "real_round", "cohort", "any_change"
        )} | values)
    write_jsonl(folder / "predictions.jsonl", predictions)
    test = [r for r in predictions if r["cohort"] == "locked_eligibility" and r["any_change"] != "unreadable"]
    target = np.array([r["any_change"] == "changed" for r in test], dtype=int)
    have_classes = 0 < target.sum() < len(test)
    metrics = {}
    if have_classes:
        weights = np.ones(len(test))
        for name in frozen["models"]:
            probability = np.array([r[name] for r in test])
            metrics[name] = {key: float(items[0]) for key, items in classification_metrics(
                target, probability, weights
            ).items()}
    report = {
        "frozen_model_sha256": digest(folder / "frozen_models.json"),
        "eligible": len(raw), "readable_locked": len(test),
        "positive_locked": int(target.sum()), "locked_series": len({r["match_id"] for r in test}),
        "positive_locked_series": len({r["match_id"] for r in test if r["any_change"] == "changed"}),
        "status": "descriptive_metrics" if have_classes else "both_classes_required_for_ranking",
        "metrics": metrics,
    }
    (folder / "validation.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    pair_strata = {}
    for row in raw:
        if row["survived"]:
            group = tuple(row[name] for name in ("match_id", "map_uid", "half", "side"))
            pair_strata.setdefault(group, Counter())[bool(row["won"])] += 1
    results = {
        "inputs_sha256": {name: digest(folder / name) for name in (
            "candidate_rounds.jsonl", "capture_audit.jsonl", "external_rounds.jsonl",
            "latency_key.jsonl", "latency_reviews.jsonl", "validation.json",
        )},
        "capture_audit": summarize_capture(folder, raw),
        "nearest_endpoints": count_results(raw),
        "fixed_delay_pilot": summarize_delay(folder),
        "complete_survivor_pairs": sum(min(c[False], c[True]) for c in pair_strata.values()),
    }
    (folder / "results.json").write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--development", type=Path, nargs=2, metavar=("BASELINE", "CONTROLS"))
    args = parser.parse_args()
    if args.development:
        freeze_models(*args.development, args.folder / "frozen_models.json")
    else:
        validate(args.folder)
