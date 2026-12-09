"""Fit grouped baselines and audit visible round-end actions from frozen inputs."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

import numpy as np
from scipy.stats import beta, binom, binomtest
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from analyze_blind_round_end import DRAWS, MEASURES, SEED, round_key, unique_index
from analyze_sequence_followup import digest
from prepare_tog_benchmark import FEATURES, write_jsonl

MODEL_DRAWS = 2_000
MODEL_SEED = 2026120947
UNREADABLE = "unreadable"
SPLITS = ("expanded", "strict", "sequence_priority", "cross_half_sensitivity")
PRE_ROUND = ("score_diff_before", "signed_round_streak_before", "facing_map_point_before", "real_round")
AT_SETTLEMENT = ("kills", "deaths", "won")
CAPTURE = ("time_gap_s", "min_source_px")
MODEL_FEATURES = {
    "prevalence": (),
    "capture_only": CAPTURE,
    "context_pre_round": PRE_ROUND,
    "context_at_settlement": PRE_ROUND + AT_SETTLEMENT,
    "vision_only": FEATURES,
    "fusion_at_settlement": FEATURES + PRE_ROUND + AT_SETTLEMENT,
}
FACTORS = (
    ("trailing_score", lambda r: r["score_diff_before"] < 0),
    ("losing_streak_ge2", lambda r: r["signed_round_streak_before"] <= -2),
    ("facing_map_point", lambda r: r["facing_map_point_before"]),
    ("late_regulation_r19_24", lambda r: r["real_round"] >= 19 if r["real_round"] <= 24 else None),
    ("at_least_one_kill", lambda r: r["kills"] > 0),
    ("died_in_round", lambda r: r["deaths"] > 0),
    ("lost_round", lambda r: not r["won"]),
    ("side_rear_fast_death_no_fire_proxy", lambda r: death_proxy(r, "ambush_proxy")),
    ("first_fire_no_damage_proxy", lambda r: death_proxy(r, "first_fire_no_damage_proxy")),
)


def death_proxy(row, name):
    if row["deaths"] and row[name] is not None:
        return bool(row[name])
    return None


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def quantile_interval(values):
    values = np.asarray(values)
    good = values[np.isfinite(values)]
    return [float(v) for v in np.quantile(good, (.025, .975))] if len(good) else None


def group_draws(rows, draws=DRAWS, seed=SEED):
    groups, ix = np.unique([row["match_id"] for row in rows], return_inverse=True)
    return np.random.default_rng(seed).multinomial(
        len(groups), np.repeat(1 / len(groups), len(groups)), size=draws
    ), ix


def risk(counts):
    denominator = counts[..., :2].sum(axis=-1)
    return np.divide(counts[..., 0], denominator, where=denominator > 0,
                     out=np.full(denominator.shape, np.nan))


def worst_case(counts):
    totals = counts.sum(axis=1)
    if not totals.all():
        return None
    low = counts[1, 0] / totals[1] - (counts[0, 0] + counts[0, 2]) / totals[0]
    high = (counts[1, 0] + counts[1, 2]) / totals[1] - counts[0, 0] / totals[0]
    return [float(low), float(high)]


def contrast(rows, measure, exposure):
    draws, group = group_draws(rows)
    counts = np.zeros((draws.shape[1], 2, 3), dtype=np.int64)
    eligible = 0
    for i, row in enumerate(rows):
        value = exposure(row)
        if value is not None:
            eligible += 1
            state = ("changed", "no_clear_change", UNREADABLE).index(row[measure])
            counts[group[i], int(value), state] += 1
    total = counts.sum(axis=0)
    resampled = (draws @ counts.reshape(draws.shape[1], 6)).reshape(-1, 2, 3)
    point = risk(total)
    sampled = risk(resampled)
    difference = sampled[:, 1] - sampled[:, 0]
    result = {
        "eligible": eligible, "ineligible": len(rows) - eligible,
        "difference_yes_minus_no": float(point[1] - point[0]) if np.isfinite(point).all() else None,
        "ci_95_cluster": quantile_interval(difference),
        "bootstrap_draws_evaluable": int(np.isfinite(difference).sum()),
        "missing_outcome_bounds": worst_case(total),
        "zero_observed_changes_in_an_arm": bool(np.any(total[:, 0] == 0)),
    }
    for i, key in enumerate(("no", "yes")):
        result[key] = {
            "changed": int(total[i, 0]), "unchanged": int(total[i, 1]), "unreadable": int(total[i, 2]),
            "observed_rate": float(point[i]) if np.isfinite(point[i]) else None,
            "ci_95_cluster": quantile_interval(sampled[:, i]),
            "series_with_observed_action": int((counts[:, i, 0] > 0).sum()),
        }
    return result


def clopper(k, n, alpha):
    if not n:
        return [None, None]
    return [
        float(beta.ppf(alpha / 2, k, n - k + 1)) if k else 0.0,
        float(beta.ppf(1 - alpha / 2, k + 1, n - k)) if k < n else 1.0,
    ]


def paired(rows, measure):
    groups = defaultdict(list)
    for row in rows:
        groups[row["pair_id"]].append(row)
    if len({r["match_id"] for r in rows}) != len(groups):
        raise ValueError("Exact paired test requires independent series")
    complete, incomplete, discord_won, discord_lost, both, neither = 0, 0, 0, 0, 0, 0
    worst_low, worst_high = 0, 0
    for entries in groups.values():
        loss, win = sorted(entries, key=lambda row: row["won"])
        if any(loss[key] != win[key] for key in ("map_uid", "match_id", "half", "side")):
            raise ValueError("Pair stratum mismatch")
        if loss["won"] or not win["won"] or not all(row["survived"] for row in entries):
            raise ValueError("Expected matched survivor win and loss")
        lo, wi = loss[measure], win[measure]
        worst_low += int(lo == "changed") - int(wi != "no_clear_change")
        worst_high += int(lo != "no_clear_change") - int(wi == "changed")
        if UNREADABLE in (lo, wi):
            incomplete += 1
            continue
        complete += 1
        if lo == wi:
            both += lo == "changed"
            neither += lo == "no_clear_change"
        else:
            discord_lost += lo == "changed"
            discord_won += wi == "changed"
    if not complete:
        raise ValueError(f"No complete pairs for {measure}")
    n = len(groups)
    discordant = discord_lost + discord_won
    # Bonferroni joint coverage for the two discordant-cell probabilities.
    lost_ci = clopper(discord_lost, complete, .025)
    won_ci = clopper(discord_won, complete, .025)
    return {
        "pairs": n, "complete": complete, "incomplete": incomplete, "both_changed": int(both),
        "neither_changed": int(neither), "loss_only": int(discord_lost), "win_only": int(discord_won),
        "risk_difference_loss_minus_win": (discord_lost - discord_won) / complete,
        "exact_mcnemar_two_sided_p": float(binomtest(discord_lost, discordant, .5).pvalue) if discordant else None,
        "conservative_ci_95": [lost_ci[0] - won_ci[1], lost_ci[1] - won_ci[0]],
        "missing_outcome_bounds": [worst_low / n, worst_high / n],
        "loss_ci_95_exact": clopper(discord_lost + both, complete, .05),
        "win_ci_95_exact": clopper(discord_won + both, complete, .05),
    }


def coverage(rows, frame):
    selected = {round_key(row) for row in rows if row["full_demo_sampling_frame"]}
    maps = {key[0] for key in selected}
    report = {}
    for scope, cohort in (
        ("all_100_series", frame),
        ("maps_with_eligible_labels", [row for row in frame if row["map_uid"] in maps]),
    ):
        vals = {}
        for by in ("all", "won", "survived", "won_by_survived"):
            denominator = Counter()
            numerator = Counter()
            for row in cohort:
                outcome = "win" if row["won"] else "loss"
                alive = "survived" if row["survived"] else "died"
                key = {"all": "all", "won": outcome, "survived": alive,
                       "won_by_survived": outcome + "_" + alive}[by]
                denominator[key] += 1
                numerator[key] += round_key(row) in selected
            vals[by] = {
                k: {"selected": numerator[k], "demo_rounds": n, "coverage": numerator[k] / n}
                for k, n in sorted(denominator.items())
            }
        report[scope] = {"maps": len({row["map_uid"] for row in cohort}), **vals}
    report["study_rounds_beyond_100_series_frame"] = len(rows) - len(selected)
    return report


def feature_matrix(rows, names):
    return np.asarray([[row.get(name) for name in names] for row in rows], dtype=np.float64)


def fit_models(rows, group_key):
    groups = np.asarray([row[group_key] for row in rows])
    labels = np.asarray([row["any_change"] == "changed" for row in rows], dtype=np.int64)
    matrices = {name: feature_matrix(rows, names) for name, names in MODEL_FEATURES.items() if names}
    predictions = {name: np.full(len(rows), np.nan) for name in MODEL_FEATURES}
    folds = []
    for group in np.unique(groups):
        test = groups == group
        train = ~test
        prior = (labels[train].sum() + .5) / (train.sum() + 1)
        folds.append({
            "group_key": group_key, "held_out": str(group), "test_ids": [
                rows[i]["observation_id"] for i in np.flatnonzero(test)
            ],
            "train_rounds": int(train.sum()), "train_positive": int(labels[train].sum()),
            "test_rounds": int(test.sum()), "test_positive": int(labels[test].sum()),
        })
        predictions["prevalence"][test] = prior
        for name, x in matrices.items():
            if len(np.unique(labels[train])) != 2:
                raise ValueError(f"Single class in training fold {group}")
            model = make_pipeline(SimpleImputer(strategy="median", keep_empty_features=True),
                                  StandardScaler(), LogisticRegression(C=1, max_iter=1000, solver="lbfgs"))
            model.fit(x[train], labels[train])
            predictions[name][test] = model.predict_proba(x[test])[:, 1]
    if not all(np.isfinite(value).all() for value in predictions.values()):
        raise ValueError("Missing out-of-fold predictions")
    return labels, predictions, folds


def classification_metrics(labels, probability, weights, rank_reference=False):
    weights = np.atleast_2d(weights)
    total = weights.sum(axis=1)
    p = np.clip(probability, 1e-8, 1 - 1e-8)
    result = {
        "brier": (weights @ ((probability - labels) ** 2)) / total,
        "log_loss": (weights @ (-labels * np.log(p) - (1 - labels) * np.log1p(-p))) / total,
    }
    if rank_reference:
        result["average_precision"] = (weights @ labels) / total
        result["roc_auc"] = np.where((weights @ labels > 0) & (weights @ (1 - labels) > 0), .5, np.nan)
        return result
    order = np.argsort(-probability, kind="stable")
    starts = np.r_[0, np.flatnonzero(np.diff(probability[order])) + 1]
    positive = np.add.reduceat(weights[:, order] * labels[order], starts, axis=1)
    negative = np.add.reduceat(weights[:, order] * (1 - labels[order]), starts, axis=1)
    cumul_p = positive.cumsum(axis=1)
    cumul_n = negative.cumsum(axis=1)
    precision = np.divide(cumul_p, cumul_p + cumul_n, where=cumul_p + cumul_n > 0,
                          out=np.zeros_like(cumul_p, dtype=float))
    num_pos, num_neg = cumul_p[:, -1], cumul_n[:, -1]
    ap = np.divide((positive * precision).sum(axis=1), num_pos, where=num_pos > 0,
                   out=np.full(len(weights), np.nan))
    result["average_precision"] = np.where(num_neg > 0, ap, np.nan)
    denom = num_pos * num_neg
    result["roc_auc"] = np.divide((positive * (num_neg[:, None] - cumul_n + .5 * negative)).sum(axis=1),
                                 denom, where=denom > 0, out=np.full(len(weights), np.nan))
    return result


def evaluate_models(rows, group_key):
    labels, predictions, folds = fit_models(rows, group_key)
    draws, ixs = group_draws(rows, MODEL_DRAWS, MODEL_SEED)
    weights = np.vstack([np.ones(len(rows), dtype=int), draws[:, ixs]])
    metrics = {
        name: classification_metrics(labels, scores, weights, rank_reference=name == "prevalence")
        for name, scores in predictions.items()
    }
    summaries = {}
    for name, model in metrics.items():
        summaries[name] = {
            k: {"value": float(values[0]), "ci_95_conditional_on_predictions": quantile_interval(values[1:])}
            for k, values in model.items()
        }
        summaries[name]["delta_brier_vs_prevalence"] = {
            "value": float(model["brier"][0] - metrics["prevalence"]["brier"][0]),
            "ci_95_conditional_on_predictions": quantile_interval(
                model["brier"][1:] - metrics["prevalence"]["brier"][1:]
            ),
        }
        precision_delta = model["average_precision"] - metrics["capture_only"]["average_precision"]
        summaries[name]["delta_average_precision_vs_capture_only"] = {
            "value": float(precision_delta[0]),
            "ci_95_conditional_on_predictions": quantile_interval(precision_delta[1:]),
        }
    outputs = [{
        "validation": group_key, "observation_id": row["observation_id"], "match_id": row["match_id"],
        "event": row["event"], "target": int(target),
        **{name: float(values[i]) for name, values in predictions.items()},
    } for i, (row, target) in enumerate(zip(rows, labels))]
    return {
        "n": len(rows), "positives": int(labels.sum()), "group_count": len(folds),
        "series_with_positives": len({row["match_id"] for row, y in zip(rows, labels) if y}),
        "metrics": summaries,
    }, folds, outputs


def power_plan():
    n_max = 2000
    discordance = np.arange(n_max + 1)
    critical = binom.ppf(.025, discordance, .5).astype(int)
    critical -= binom.cdf(critical, discordance, .5) > .025
    scenarios = []
    for delta, q in ((.05, .15), (.05, .25), (.10, .15), (.10, .25)):
        direction_probability = .5 + delta / (2 * q)
        conditional = (binom.cdf(critical, discordance, direction_probability)
                       + binom.sf(discordance - critical - 1, discordance, direction_probability))
        for n in range(1, n_max + 1):
            d = discordance[:n + 1]
            power = float(binom.pmf(d, n, q) @ conditional[:n + 1])
            if power >= .8:
                scenarios.append({"difference": delta, "discordant_fraction": q,
                                  "complete_independent_pairs": n, "exact_power": power})
                break
    return scenarios


def mask_summary(rows):
    outcomes = {}
    for key in SPLITS:
        selected = [row for row in rows if row[key]]
        outcomes[key] = {
            "rounds": len(selected), "series": len({row["match_id"] for row in selected}),
            "maps": len({row["map_uid"] for row in selected}),
            "identical_endpoint_hashes": sum(len(set(row["masked_sha256"])) == 1 for row in selected),
            "endpoint_gap_seconds": {
                name: float(value) for name, value in zip(("min", "p25", "median", "p75", "max"),
                    np.quantile([row["time_gap_s"] for row in selected], (0, .25, .5, .75, 1)))
            },
            "outcome_contrasts": {m: contrast(selected, m, lambda r: not r["won"]) for m in MEASURES},
        }
    return outcomes


def run(folder):
    manifest = json.loads((folder / "input_manifest.json").read_text())
    for name, expected in manifest["public_dataset_sha256"].items():
        if digest(folder / name) != expected:
            raise ValueError(f"Benchmark input hash differs for {name}")
    rows = read_jsonl(folder / "round_labels.jsonl")
    frame = read_jsonl(folder / "sampling_frame.jsonl")
    images = unique_index(read_jsonl(folder / "image_features.jsonl"), lambda row: row["observation_id"])
    if images.keys() != {row["observation_id"] for row in rows}:
        raise ValueError("Image features must cover every frozen observation")
    for row in rows:
        features = images[row["observation_id"]]
        if features["masked_sha256"] != row["masked_sha256"]:
            raise ValueError("Image features point to different masked frames")
        row.update({name: features[name] for name in ("min_source_px", *FEATURES)})
    expanded = [row for row in rows if row["expanded"]]
    scored = [row for row in expanded if row["any_change"] != UNREADABLE]
    survival = [row for row in rows if row["strict"]]
    result = {
        "cohorts": mask_summary(rows),
        "strict_exact_analysis": {m: paired(survival, m) for m in MEASURES},
        "sampling_frame_audit": coverage(expanded, frame),
        "factor_contrasts": {name: contrast(expanded, "any_change", indicator) for name, indicator in FACTORS},
        "prospective_paired_power": power_plan(),
        "baselines": {},
    }
    predictions, splits = [], []
    for key in ("match_id", "event"):
        summary, folds, outputs = evaluate_models(scored, key)
        result["baselines"][key] = summary
        predictions.extend(outputs)
        splits.extend(folds)
    write_jsonl(folder / "splits.jsonl", splits)
    write_jsonl(folder / "out_of_fold_predictions.jsonl", predictions)
    (folder / "results.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    run(parser.parse_args().folder)
