"""Score a completed independent review without opening any source footage."""

import argparse
import json
from pathlib import Path

import numpy as np

from analyze_blind_round_end import LABELS, MEASURES, composite, unique_index
from analyze_sequence_followup import digest
from analyze_tog_benchmark import group_draws, quantile_interval, read_jsonl

STATES = ("changed", "no_clear_change", "unreadable")


def statistics(tables):
    total = tables.sum(axis=(-2, -1))
    observed = np.trace(tables, axis1=-2, axis2=-1) / total
    marginals = (tables.sum(axis=-1) * tables.sum(axis=-2)).sum(axis=-1)
    expected = marginals / total ** 2
    kappa = np.divide(observed - expected, 1 - expected, where=expected < 1,
                      out=np.full(total.shape, np.nan))
    changed = tables[..., 0, :].sum(axis=-1) + tables[..., :, 0].sum(axis=-1)
    positive_agreement = np.divide(2 * tables[..., 0, 0], changed, where=changed > 0,
                                  out=np.full(total.shape, np.nan))
    return {"agreement": observed, "cohens_kappa": kappa, "positive_agreement": positive_agreement}


def run(ledger, private_key, reviewed_form):
    labels = unique_index(read_jsonl(ledger), lambda row: row["observation_id"])
    keys = unique_index(read_jsonl(private_key), lambda row: row["review_id"])
    second = unique_index(read_jsonl(reviewed_form), lambda row: row["review_id"])
    if keys.keys() != second.keys() or not all(
        {row.get("head_change"), row.get("mouth_change")} <= LABELS for row in second.values()
    ):
        raise ValueError("A valid head and mouth decision is required for every review ID")
    references, comparisons = [], []
    for review_id, key in sorted(keys.items()):
        expected_image = private_key.parent / "reviewer_material" / "pairs" / f"{review_id}.png"
        if digest(expected_image) != key["sheet_sha256"]:
            raise ValueError(f"Image hash mismatch for {review_id}")
        reference = labels[key["observation_id"]]
        review = dict(second[review_id])
        review["any_change"] = composite(review["head_change"], review["mouth_change"])
        references.append(reference)
        comparisons.append(review)
    draws, group = group_draws(references)
    output = {"rounds": len(references), "series": draws.shape[1], "measures": {}}
    for measure in MEASURES:
        cells = np.zeros((draws.shape[1], 3, 3), dtype=np.int64)
        for g, ref, reviewed in zip(group, references, comparisons):
            cells[g, STATES.index(ref[measure]), STATES.index(reviewed[measure])] += 1
        table = cells.sum(axis=0)
        resampled = (draws @ cells.reshape(draws.shape[1], 9)).reshape(-1, 3, 3)
        scores = statistics(np.concatenate([table[None, ...], resampled], axis=0))
        output["measures"][measure] = {
            "states": list(STATES), "confusion_reference_by_independent": table.tolist(),
            **{name: {
                "value": float(values[0]) if np.isfinite(values[0]) else None,
                "ci_95_cluster": quantile_interval(values[1:]),
            } for name, values in scores.items()},
        }
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("private_key", type=Path)
    parser.add_argument("reviewed_form", type=Path)
    print(json.dumps(run(**vars(parser.parse_args())), indent=2, allow_nan=False))
