"""Re-estimate facial-action performance after capture control and grouped validation."""

import argparse
from collections import defaultdict
import json
from pathlib import Path

import numpy as np
from scipy.stats import binomtest
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from analyze_blind_round_end import MEASURES, unique_index
from analyze_sequence_followup import digest
from analyze_tog_benchmark import (
    CAPTURE, FACTORS, FEATURES, MODEL_DRAWS, PRE_ROUND, UNREADABLE, classification_metrics,
    contrast, feature_matrix, group_draws, paired, quantile_interval, read_jsonl,
)
from prepare_tog_benchmark import write_jsonl
from prepare_tog_capture_controls import SHORT_GAP, STABILIZED, STABILIZED_WITH_SHIFT

REPEATS = 12
FOLDS = 3
SEED = 2026120981
MODELS = {
    "prevalence": (),
    "capture_only": CAPTURE,
    "context_pre_round": PRE_ROUND,
    "legacy_image_only": FEATURES,
    "capture_plus_legacy_image": CAPTURE + FEATURES,
    "stabilized_with_shift": STABILIZED_WITH_SHIFT,
    "capture_plus_stabilized_residual": CAPTURE + STABILIZED,
    "capture_plus_stabilized": CAPTURE + STABILIZED_WITH_SHIFT,
    "capture_stabilized_plus_pre_round": CAPTURE + STABILIZED_WITH_SHIFT + PRE_ROUND,
}
MAIN_METRICS = ("average_precision", "roc_auc", "brier", "log_loss")
CONTROL_METRICS = ("gray_mad", "normalized_rmse", "registered_rmse", "registered_bottom_rmse", "estimated_shift_px")


def counts(labels, groups):
    return {"rounds": len(labels), "positives": int(labels.sum()), "groups": len(set(groups)),
            "positive_groups": len(set(groups[labels == 1]))}


def outcome_arrays(rows, key):
    labels = np.asarray([row["any_change"] == "changed" for row in rows], dtype=np.int64)
    groups = np.asarray([row[key] for row in rows])
    return labels, groups


def grouped_splits(groups, labels):
    unique, ix = np.unique(groups, return_inverse=True)
    total = np.bincount(ix)
    positives = np.bincount(ix, weights=labels).astype(int)
    rng = np.random.default_rng(SEED)
    for rep in range(REPEATS):
        positive_groups = rng.permutation(np.flatnonzero(positives))
        other_groups = rng.permutation(np.flatnonzero(positives == 0))
        fold_n = np.zeros(FOLDS, dtype=int)
        fold_pos = np.zeros(FOLDS, dtype=int)
        assignments = np.full(len(unique), -1)
        for group in np.r_[positive_groups, other_groups]:
            order = rng.permutation(FOLDS)
            target = min(order, key=lambda k: (fold_pos[k] if positives[group] else 0, fold_n[k]))
            assignments[group] = target
            fold_n[target] += total[group]
            fold_pos[target] += positives[group]
        for fold in range(FOLDS):
            yield rep, fold, assignments[ix] == fold


def score_fold(labels, matrices, test):
    train = ~test
    if not 0 < labels[train].sum() < train.sum():
        raise ValueError("A training block contains only one class")
    scores = {"prevalence": np.full(test.sum(), (labels[train].sum() + .5) / (train.sum() + 1))}
    for model, x in matrices.items():
        fit = make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True),
                            StandardScaler(), LogisticRegression(C=1, max_iter=1000, solver="lbfgs"))
        fit.fit(x[train], labels[train])
        scores[model] = fit.predict_proba(x[test])[:, 1]
    return scores


def score_summary(points, compare="capture_only"):
    summary = {}
    for model, metrics in points.items():
        summary[model] = {}
        for metric, series in metrics.items():
            summary[model][metric] = {
                "value": float(series[0]),
                "ci_95_fixed_predictions": quantile_interval(series[1:]),
            }
            delta = series - points[compare][metric]
            summary[model][metric + "_delta_vs_capture"] = {
                "value": float(delta[0]),
                "ci_95_fixed_predictions": quantile_interval(delta[1:]),
            }
    return summary


def grouped_evaluation(rows, matrices, scope, group_key, mode, draws=MODEL_DRAWS):
    labels, groups = outcome_arrays(rows, group_key)
    cluster_weights, ix = group_draws(rows, draws, SEED)
    weights = np.vstack([np.ones(len(rows), dtype=int), cluster_weights[:, ix]])
    if mode == "within_fold":
        if len(set(groups[labels == 1])) < FOLDS or len(set(groups[labels == 0])) < FOLDS:
            return {**counts(labels, groups), "status": "insufficient_class_groups"}, [], []
        blocks = grouped_splits(groups, labels)
    else:
        blocks = ((0, i, groups == group) for i, group in enumerate(sorted(set(groups))))
    split_records, out_records = [], []
    sums = {model: {key: np.zeros(len(weights), dtype=float) for key in MAIN_METRICS} for model in MODELS}
    denominators = {key: np.zeros(len(weights), dtype=int) for key in MAIN_METRICS}
    pooled = {model: np.full(len(rows), np.nan) for model in MODELS}
    for repeat, num, test in blocks:
        indexes = np.flatnonzero(test)
        y = labels[test]
        train = ~test
        if mode == "within_fold" and not 0 < y.sum() < len(y):
            raise ValueError(f"Unstratified {group_key} {repeat}/{num}")
        estimates = score_fold(labels, matrices, test)
        split_records.append({
            "cohort": scope, "group_key": group_key, "validation": mode, "repeat": repeat, "fold": num,
            "test_groups": sorted(set(groups[test])), "train_rounds": int(train.sum()),
            "train_positive": int(labels[train].sum()), "test_rounds": len(indexes),
            "test_positive": int(y.sum()), "test_ids": [rows[i]["observation_id"] for i in indexes],
        })
        for j, i in enumerate(indexes):
            out_records.append({
                "cohort": scope, "group_key": group_key, "validation": mode, "repeat": repeat, "fold": num,
                "observation_id": rows[i]["observation_id"], "match_id": rows[i]["match_id"],
                "event": rows[i]["event"], "target": int(y[j]),
                **{name: float(values[j]) for name, values in estimates.items()},
            })
        if mode == "pooled_loso":
            for name, values in estimates.items():
                pooled[name][test] = values
            continue
        w = weights[:, test]
        n = w.sum(axis=1)
        n_pos = w @ y
        valid_rank = (n_pos > 0) & (n_pos < n)
        has_rows = n > 0
        denominator = {key: n * (valid_rank if key in ("average_precision", "roc_auc") else has_rows)
                       for key in MAIN_METRICS}
        for key in MAIN_METRICS:
            denominators[key] += denominator[key]
        for name, values in estimates.items():
            scores = classification_metrics(y, values, w[has_rows], rank_reference=name == "prevalence")
            for key, predicted in scores.items():
                sums[name][key][has_rows] += np.nan_to_num(predicted) * denominator[key][has_rows]
    if mode == "pooled_loso":
        points = {name: classification_metrics(labels, values, weights, rank_reference=name == "prevalence")
                  for name, values in pooled.items()}
    else:
        points = {
            model: {
                key: np.divide(score, denominators[key], where=denominators[key] > 0,
                               out=np.full(len(weights), np.nan))
                for key, score in results.items()
            } for model, results in sums.items()
        }
    valid_draws = int(np.isfinite(points["capture_only"]["average_precision"][1:]).sum())
    return {
        **counts(labels, groups), "status": "complete", "folds": len(split_records),
        "bootstrap_draws_evaluable_for_ranking": valid_draws, "metrics": score_summary(points),
    }, split_records, out_records


def leave_pair_groups_out(rows, matrices, group_key):
    labels, groups = outcome_arrays(rows, group_key)
    bootstrap, ix = group_draws(rows, MODEL_DRAWS, SEED)
    weights = np.vstack([np.ones(bootstrap.shape[1], dtype=int), bootstrap])
    comparisons = defaultdict(list)
    for i in np.flatnonzero(labels):
        for j in np.flatnonzero(labels == 0):
            if groups[i] != groups[j]:
                comparisons[tuple(sorted((groups[i], groups[j])))].append((i, j))
    shape = (weights.shape[1], weights.shape[1])
    totals = np.zeros(shape, dtype=float)
    correct = {name: np.zeros(shape, dtype=float) for name in MODELS}
    for excluded, tests in sorted(comparisons.items()):
        test = np.isin(groups, excluded)
        scores = score_fold(labels, matrices, test)
        key = {value: index for index, value in enumerate(np.flatnonzero(test))}
        for pos, neg in tests:
            index = ix[pos], ix[neg]
            totals[index] += 1
            for name, values in scores.items():
                delta = values[key[pos]] - values[key[neg]]
                correct[name][index] += 1 if delta > 1e-12 else 0 if delta < -1e-12 else .5
    support = np.einsum("bi,ij,bj->b", weights, totals, weights, optimize=True)
    estimates = {
        name: {"auc_same_fit": np.divide(np.einsum("bi,ij,bj->b", weights, cells, weights, optimize=True),
                                        support, out=np.full(len(weights), np.nan), where=support > 0)}
        for name, cells in correct.items()
    }
    return {"cross_group_pairs": int(support[0]), "training_fits_per_model": len(comparisons),
            "metrics": score_summary(estimates)}


def short_window_influence(rows, matrices):
    labels, series = outcome_arrays(rows, "match_id")
    output = []
    for omitted in sorted(set(series[labels == 1])):
        keep = series != omitted
        retained = [row for row, use in zip(rows, keep) if use]
        features = {key: values[keep] for key, values in matrices.items()}
        summary, _, _ = grouped_evaluation(
            retained, features, "max_half_second", "match_id", "within_fold", draws=0
        )
        output.append({
            "omitted_positive_series": omitted,
            "rounds": summary["rounds"],
            "positives": summary["positives"],
            "metrics": {
                name: {key: metric["value"] for key, metric in scores.items()}
                for name, scores in summary["metrics"].items()
            },
        })
    return output


def outcome_audit(rows):
    survived = [row for row in rows if row["survived"]]
    selected = {
        "all": rows,
        "max_half_second": [row for row in rows if row["time_gap_s"] <= SHORT_GAP],
        "max_quarter_second": [row for row in rows if row["time_gap_s"] <= .25],
        "survivors": survived,
        "survivors_max_half_second": [row for row in survived if row["time_gap_s"] <= SHORT_GAP],
    }
    output = {}
    for cohort, entries in selected.items():
        output[cohort] = {
            "rounds": len(entries), "series": len({row["match_id"] for row in entries}),
            "outcome_contrasts": {m: contrast(entries, m, lambda r: not r["won"]) for m in MEASURES},
        }
    output["survivor_factor_contrasts"] = {
        name: contrast(survived, "any_change", indicator) for name, indicator in FACTORS
    }
    return output


def perturbation_report(rows):
    result = {}
    for control in rows[0]["differences"]:
        observations = [row["differences"][control] for row in rows]
        result[control] = {
            key: {"median": float(np.median([o[key] for o in observations])),
                  "range": [min(o[key] for o in observations), max(o[key] for o in observations)]}
            for key in CONTROL_METRICS
        }
    return {"rounds": len(rows), "controls": result}


def neighbor_report(rows):
    result = {}
    for key in CONTROL_METRICS:
        values = {phase: np.array([row["differences"][phase][key] for row in rows])
                  for phase in ("pre_neighbor", "settlement", "post_neighbor")}
        within = (values["pre_neighbor"] + values["post_neighbor"]) / 2
        differences = values["settlement"] - within
        groups = defaultdict(list)
        for row, value in zip(rows, differences):
            groups[row["match_id"]].append(value)
        series = np.array([np.median(nums) for nums in groups.values()])
        non_ties = series[np.abs(series) > 1e-10]
        result[key] = {
            "median_neighbor_reference": float(np.median(within)),
            "median_settlement": float(np.median(values["settlement"])),
            "median_within_round_difference": float(np.median(differences)),
            "series_positive_differences": int(sum(non_ties > 0)),
            "series_nonties": len(non_ties),
            "series_sign_p_two_sided": float(binomtest(int(sum(non_ties > 0)), len(non_ties), .5).pvalue)
            if len(non_ties) else None,
        }
    return {"rounds": len(rows), "series": len({row["match_id"] for row in rows}),
            "strict_rounds": sum(row["strict"] for row in rows),
            "with_composite_change": sum(row["any_change"] == "changed" for row in rows),
            "metrics": result}


def run(baseline, folder):
    manifest = json.loads((folder / "input_manifest.json").read_text())
    for name, sha in manifest["prior_benchmark_sha256"].items():
        if digest(baseline / name) != sha:
            raise ValueError(f"Original benchmark {name} has changed")
    for name, info in manifest["reanalysis_inputs"].items():
        if digest(folder / name) != info["sha256"] or len(read_jsonl(folder / name)) != info["rows"]:
            raise ValueError(f"New input {name} has changed")
    records = read_jsonl(baseline / "round_labels.jsonl")
    old_features = unique_index(read_jsonl(baseline / "image_features.jsonl"), lambda row: row["observation_id"])
    new_features = unique_index(read_jsonl(folder / "stabilized_features.jsonl"), lambda row: row["observation_id"])
    for row in records:
        identifier = row["observation_id"]
        old, new = old_features[identifier], new_features[identifier]
        if row["masked_sha256"] != old["masked_sha256"] or row["masked_sha256"] != new["masked_sha256"]:
            raise ValueError(f"Frame provenance differs for {identifier}")
        row.update({name: old[name] for name in (*FEATURES, "min_source_px")})
        row.update({name: new[name] for name in STABILIZED_WITH_SHIFT})
    expanded = [row for row in records if row["expanded"]]
    scored = [row for row in expanded if row["any_change"] != UNREADABLE]
    strict = [row for row in records if row["strict"]]
    results = {
        "predeclared_model_inputs": MODELS,
        "cross_validation_seed": SEED, "repeated_folds": FOLDS, "repeats": REPEATS,
        "bootstrap_draws": MODEL_DRAWS, "risk_sensitivity": outcome_audit(expanded),
        "strict_exact_analysis": {m: paired(strict, m) for m in MEASURES},
        "digital_perturbations": perturbation_report(read_jsonl(folder / "synthetic_checks.jsonl")),
        "neighboring_frames": neighbor_report(read_jsonl(folder / "sequence_checks.jsonl")),
        "models": {}, "ranking_sensitivity": {},
    }
    splits, predictions = [], []
    for name, sample in (("expanded", scored), ("max_half_second", [
        row for row in scored if row["time_gap_s"] <= SHORT_GAP
    ])):
        matrices = {key: feature_matrix(sample, fields) for key, fields in MODELS.items() if fields}
        results["models"][name] = {}
        for grouping in ("match_id", "event"):
            summary, split, pred = grouped_evaluation(sample, matrices, name, grouping, "within_fold")
            results["models"][name][grouping] = summary
            splits.extend(split)
            predictions.extend(pred)
        if name == "expanded":
            for grouping in ("match_id", "event"):
                results["ranking_sensitivity"][grouping] = leave_pair_groups_out(sample, matrices, grouping)
            summary, split, pred = grouped_evaluation(sample, matrices, name, "match_id", "pooled_loso")
            results["original_validation_on_same_cases"] = summary
            splits.extend(split)
            predictions.extend(pred)
        else:
            results["short_window_followup"] = {
                "ranking_sensitivity": {
                    grouping: leave_pair_groups_out(sample, matrices, grouping)
                    for grouping in ("match_id", "event")
                },
                "omit_one_positive_series": short_window_influence(sample, matrices),
            }
    (folder / "results.json").write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")
    write_jsonl(folder / "splits.jsonl", splits)
    write_jsonl(folder / "out_of_fold_predictions.jsonl", predictions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("folder", type=Path)
    run(**vars(parser.parse_args()))
