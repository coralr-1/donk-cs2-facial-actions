"""Summarize observation coverage and complete matched contrasts without imputing actions."""

import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd
from scipy.stats import binomtest


STATUSES = {"valid", "camera_missing", "face_unclear", "camera_changed", "event_not_bracketed", "incomplete_review"}
CONFIRMED = {"donk_named", "donk_continuous"}
ROLES = ["case", "matched_control", "quiet_control"]


def load_review(directory):
    schedule_path = directory / "review_schedule.parquet"
    manifest = json.loads((directory / "schedule_manifest.json").read_text())
    if hashlib.sha256(schedule_path.read_bytes()).hexdigest() != manifest["sha256"]:
        raise ValueError("The locked schedule was modified")
    schedule = pd.read_parquet(schedule_path)
    reviewed = pd.read_json(directory / "reviews.jsonl", lines=True)
    if not reviewed.window_id.is_unique or not set(reviewed.window_id).issubset(schedule.window_id):
        raise ValueError("Each recorded review must refer to one unique scheduled window")
    if not set(reviewed.status).issubset(STATUSES):
        raise ValueError("Unexpected window review status")
    usable = reviewed.status.eq("valid")
    if not reviewed.action_change.notna().eq(usable).all():
        raise ValueError("Unsupported action outcome or missing result on a valid window")
    valid = reviewed[usable]
    if not (valid.pre_camera.isin(CONFIRMED) & valid.post_camera.isin(CONFIRMED)
            & (valid.aligned_anchor_s - valid.pre_s).between(0.2, 2.0)
            & (valid.post_s - valid.aligned_anchor_s).between(0.2, 2.0)
            & valid.pre_action.notna() & valid.post_action.notna()).all():
        raise ValueError("An included window fails the agreed identity or timing criteria")
    combined = schedule.merge(reviewed, on="window_id", how="left", validate="one_to_one")
    combined["action_change"] = combined.action_change.astype("boolean")
    combined["status"] = combined.status.fillna("not_reviewed")
    return combined, manifest


def matched_contrasts(windows):
    table = windows.pivot(index=["family", "set_id"], columns="role", values="action_change")
    records = []
    for (family, role), design in windows[windows.role.ne("case")].groupby(["family", "role"]):
        available = table.xs(family).loc[design.set_id, ["case", role]]
        complete = available.dropna().astype(int)
        differences = complete["case"] - complete[role]
        case_only = int(differences.eq(1).sum())
        control_only = int(differences.eq(-1).sum())
        discordant = case_only + control_only
        records.append(dict(family=family, control=role, planned_sets=len(design), complete_sets=len(complete),
                            case_only_change=case_only, control_only_change=control_only,
                            both_change=int(complete.sum(axis=1).eq(2).sum()),
                            neither_change=int(complete.sum(axis=1).eq(0).sum()),
                            paired_risk_difference=float(differences.mean()) if len(complete) else None,
                            exact_mcnemar_p=binomtest(case_only, discordant, 0.5).pvalue if discordant >= 10 else None))
    return pd.DataFrame(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, required=True)
    args = parser.parse_args()
    windows, manifest = load_review(args.directory)
    coverage = (windows.groupby(["family", "role", "status"]).size()
                .rename("windows").reset_index())
    contrasts = matched_contrasts(windows)
    strata = (windows.groupby(["late", "trailing", "won", "status"]).size()
              .rename("windows").reset_index())
    results = dict(
        schedule=manifest,
        window_status={k: int(v) for k, v in windows.status.value_counts().items()},
        named_pre_frames=int(windows.pre_camera.isin(CONFIRMED).sum()),
        named_post_frames=int(windows.post_camera.isin(CONFIRMED).sum()),
        visible_changes=int(windows.action_change.sum()),
        coverage=json.loads(coverage.to_json(orient="records")),
        context_coverage=json.loads(strata.to_json(orient="records")),
        contrasts=json.loads(contrasts.to_json(orient="records")),
    )
    windows.to_parquet(args.directory / "reviewed_windows.parquet", index=False)
    (args.directory / "results.json").write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")
    print(json.dumps(results["window_status"], indent=2))
    print(contrasts.to_string(index=False))


if __name__ == "__main__":
    main()
