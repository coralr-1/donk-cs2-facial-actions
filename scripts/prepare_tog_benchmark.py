"""Rebuild frozen round cohorts and extract endpoint image features for the TOG study."""

import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image, ImageDraw
import pyarrow.parquet as pq

from analyze_blind_round_end import join, read_rows, round_key, unique_index
from analyze_round_end_extension import join_extension
from analyze_same_half_followup import extend_demo
from analyze_sequence_followup import digest, review_sequences

BASE = "blind_round_end_2026-12-09"
CONTINUOUS = "blind_round_end_sequences_2026-12-09"
CROSS_HALF = "blind_round_end_extension_2026-12-09"
FOLLOWUPS = (
    "blind_round_end_same_half_2026-12-09",
    "blind_round_end_independent_controls_2026-12-09",
    "blind_round_end_multiseries_2026-12-09",
)
SEED = 2026120949
FRAME_COLUMNS = (
    "map_uid", "real_round", "match_id", "event_name", "won", "survived",
    "score_for_before", "score_against_before", "side_rear_fast_death_no_fire_candidate",
    "donk_fired_first_no_damage_candidate",
)
SUPPLEMENT_EVENT = {
    "2396577": "Esports World Cup 2026",
    "2398720": "ESL Pro League Season 24",
    "2400208": "BLAST Rivals 2026 Season 2",
}
FEATURES = (
    "gray_mad", "normalized_rmse", "lower_crop_rmse", "gradient_mad", "mean_luma_delta",
)


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(row, ensure_ascii=False, allow_nan=False) + "\n" for row in rows))


def collect_sources(root, demo_path):
    experiments = root / "experiments"
    original = [(BASE, row) for row in join(experiments / BASE, demo_path)]
    continuous = [
        (CONTINUOUS, row)
        for group in review_sequences(experiments / CONTINUOUS, demo_path).values()
        if all(row["window_limit_s"] == 2 for row in group)
        for row in group
    ]
    cross_half = [
        (CROSS_HALF, row) for row in join_extension(experiments / CROSS_HALF, demo_path)
        if row["pair_type"] == "cross_half"
    ]
    strict = list(continuous)
    with TemporaryDirectory() as temp:
        current_demo = demo_path
        for index, name in enumerate(FOLLOWUPS):
            next_demo = Path(temp) / f"demo_{index}.parquet"
            extend_demo(current_demo, experiments / name, next_demo)
            strict.extend(
                (name, row) for row in join_extension(experiments / name, next_demo)
                if row["pair_type"] == "same_half" and row["settlement_basis"] == "numeric_score"
            )
            current_demo = next_demo
    return original, strict, cross_half


def create_ledger(root, demo_path):
    original, strict, cross_half = collect_sources(root, demo_path)
    base_context = sorted(pq.read_table(demo_path, columns=list(FRAME_COLUMNS)).to_pylist(), key=round_key)
    context = unique_index(base_context, round_key)
    strict_index = unique_index(strict, lambda item: round_key(item[1]))
    expanded_index = unique_index(original, lambda item: round_key(item[1]))
    for key, item in strict_index.items():
        expanded_index.setdefault(key, item)
    cross_index = dict(expanded_index)
    for name, row in cross_half:
        cross_index.setdefault(round_key(row), (name, row))
    # Keep both observations for the rounds with competing frozen reviews.
    source_rows = {(name, round_key(row)): row for name, row in original + strict + cross_half}
    sequence_keys = {
        name: read_rows(root / "experiments" / name / "sequence_key.jsonl", lambda row: row["sequence_id"])
        for name in sorted({name for name, key in source_rows if name != BASE})
    }
    records = []
    ordered = sorted(source_rows.items(), key=lambda item: (item[0][1], item[0][0]))
    for (name, key), row in ordered:
        demo = row["demo"]
        match = str(row["match_id"])
        baseline = context.get(key, {})
        flags = {
            "expanded": expanded_index.get(key, (None,))[0] == name,
            "strict": strict_index.get(key, (None,))[0] == name,
            "cross_half_sensitivity": cross_index.get(key, (None,))[0] == name,
            "sequence_priority": (
                key in expanded_index and (strict_index.get(key) or expanded_index[key])[0] == name
            ),
        }
        pair = None
        if name == BASE:
            side = row["A_phase"]
            sample = row["pair_id"]
            letters = ("A", "B") if side == "before" else ("B", "A")
            frame_ids = [f"{sample}_{letter}" for letter in letters]
            frame_sha = [row["masked_sha256"][letter] for letter in letters]
        else:
            sample = row["sequence_id"]
            pair = f"{name}/{row['set_id']}" if flags["strict"] else None
            sequence = sequence_keys[name][sample]
            endpoints = [sequence["before"][-1], sequence["after"][0]]
            frame_ids = [frame["frame_id"] for frame in endpoints]
            if frame_ids != [row["before_frame_id"], row["after_frame_id"]]:
                raise ValueError(f"Inconsistent joined frame IDs for {sample}")
            frame_sha = [frame["masked_sha256"] for frame in endpoints]
        records.append({
            "observation_id": f"{name}/{sample}", "batch": name, "sample_id": sample,
            "map_uid": key[0], "real_round": key[1], "match_id": match,
            "event": baseline.get("event_name") or SUPPLEMENT_EVENT[match],
            "pair_id": pair, **flags,
            "head_change": row["head_change"], "mouth_change": row["mouth_change"],
            "any_change": row["any_change"], "won": bool(demo["won"]),
            "survived": bool(demo["survived"]), "half": int(demo["half"]), "side": demo["side"],
            "score_diff_before": int(demo["score_for_before"] - demo["score_against_before"]),
            "signed_round_streak_before": int(demo["signed_round_streak_before"]),
            "facing_map_point_before": bool(demo["facing_map_point_before"]),
            "kills": int(demo["kills"]), "deaths": int(demo["deaths"]),
            "ambush_proxy": baseline.get("side_rear_fast_death_no_fire_candidate"),
            "first_fire_no_damage_proxy": baseline.get("donk_fired_first_no_damage_candidate"),
            "full_demo_sampling_frame": bool(baseline),
            "time_gap_s": round(row["after_vod_s"] - row["before_vod_s"], 6),
            "cut_away_between_samples": row.get("cut_away_between_samples"),
            "settlement_basis": row.get("settlement_basis", "archived_settlement_bounds"),
            "before_vod_s": row["before_vod_s"], "after_vod_s": row["after_vod_s"],
            "masked_files": [f"experiments/{name}/masked_frames/{frame}.png" for frame in frame_ids],
            "masked_sha256": frame_sha,
        })
    for name, expected in (("expanded", 93), ("strict", 14), ("cross_half_sensitivity", 97), ("sequence_priority", 93)):
        subset = [row for row in records if row[name]]
        unique_index(subset, round_key)
        if len(subset) != expected:
            raise ValueError(f"{name} expected {expected} unique rounds, found {len(subset)}")
    return records, base_context


def open_endpoints(root, row):
    paths = [root / name for name in row["masked_files"]]
    if [digest(path) for path in paths] != row["masked_sha256"]:
        raise ValueError(f"Image hash mismatch for {row['observation_id']}")
    endpoints = []
    for path in paths:
        with Image.open(path) as img:
            endpoints.append(img.convert("RGB"))
    return endpoints


def image_features(images):
    a, b = [
        np.asarray(img.convert("L").resize((48, 48), Image.Resampling.BILINEAR), dtype=np.float64) / 255
        for img in images
    ]
    whiten = [(img - img.mean()) / max(img.std(), 1 / 255) for img in (a, b)]
    dz = whiten[1] - whiten[0]
    gx = np.abs(np.diff(whiten[1], axis=1) - np.diff(whiten[0], axis=1)).mean()
    gy = np.abs(np.diff(whiten[1], axis=0) - np.diff(whiten[0], axis=0)).mean()
    return dict(zip(FEATURES, (abs(b - a).mean(), np.sqrt((dz ** 2).mean()),
                              np.sqrt((dz[24:] ** 2).mean()), (gx + gy) / 2, abs(b.mean() - a.mean()))))


def make_review_kit(root, folder, records):
    sheets = folder / "reviewer_material" / "pairs"
    sheets.mkdir(parents=True, exist_ok=True)
    strict = [row for row in records if row["strict"]]
    ordered = strict + [row for row in records if row["expanded"] and not row["strict"]]
    # One interpretation per round, favouring the strict protocol where views overlap.
    by_round = {}
    for row in ordered:
        by_round.setdefault(round_key(row), row)
    pool = list(by_round.values())
    rng = np.random.default_rng(SEED)
    keys, forms = [], []
    for index, position in enumerate(rng.permutation(len(pool)), start=1):
        row = pool[position]
        reverse = bool(rng.integers(2))
        endpoints = open_endpoints(root, row)
        if reverse:
            endpoints.reverse()
        review_id = f"R{index:03}"
        sheet = Image.new("RGB", (580, 294), "#18252e")
        draw = ImageDraw.Draw(sheet)
        for i, endpoint in enumerate(endpoints):
            endpoint = endpoint.resize(
                tuple(round(size * min(260 / endpoint.width, 244 / endpoint.height)) for size in endpoint.size),
                Image.Resampling.BICUBIC,
            )
            x = 290 * i
            draw.text((x + 14, 12), f"{review_id}  {'AB'[i]}", fill="white")
            sheet.paste(endpoint, (x + (290 - endpoint.width) // 2, 35))
        file = sheets / f"{review_id}.png"
        sheet.save(file)
        keys.append({
            "review_id": review_id, "observation_id": row["observation_id"],
            "side_A_phase": "after" if reverse else "before", "sheet_sha256": digest(file),
        })
        forms.append({"review_id": review_id, "head_change": None, "mouth_change": None, "note": ""})
    write_jsonl(folder / "mapping_keep_private.jsonl", keys)
    write_jsonl(sheets.parent / "review_form.jsonl", forms)
    (sheets.parent / "README.md").write_text(
        "# Independent endpoint review\n\n"
        "Review both face crops for every ID. Record head_change and mouth_change as changed, "
        "no_clear_change, or unreadable. Use changed for a clearly visible change in head position "
        "or orientation, or in opening or closing of the lips or jaw. Use unreadable if either endpoint "
        "prevents a reliable decision. Record observations independently of match footage or existing labels.\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--extract-images", action="store_true")
    parser.add_argument("--review-kit", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    demo_path = args.root / "data/rounds_analysis.parquet"
    records, frame = create_ledger(args.root, demo_path)
    write_jsonl(args.output / "round_labels.jsonl", records)
    sampling_path = args.output / "sampling_frame.jsonl"
    sampling = [
        {key: row[key] for key in ("map_uid", "real_round", "match_id", "event_name", "won",
                                  "survived", "score_for_before", "score_against_before")}
        for row in frame
    ]
    write_jsonl(sampling_path, sampling)
    if args.extract_images:
        features = []
        for row in records:
            images = open_endpoints(args.root, row)
            features.append({
                "observation_id": row["observation_id"], "masked_sha256": row["masked_sha256"],
                "min_source_px": min(dim for img in images for dim in img.size), **image_features(images),
            })
        write_jsonl(args.output / "image_features.jsonl", features)
    if args.review_kit:
        make_review_kit(args.root, args.review_kit, records)
    manifests = {}
    for name in (BASE, CONTINUOUS, CROSS_HALF, *FOLLOWUPS):
        folder = args.root / "experiments" / name
        for path in sorted(folder.glob("*")):
            if "freeze" in path.name or path.name in {"pair_key.jsonl", "sequence_key.jsonl", "demo_supplement.jsonl"}:
                manifests[str(path.relative_to(args.root))] = digest(path)
    metadata = {
        "frozen_inputs_sha256": manifests,
        "public_dataset_sha256": {
            name: digest(args.output / name) for name in
            ("round_labels.jsonl", "sampling_frame.jsonl", "image_features.jsonl")
        },
        "review_kit_seed": SEED,
    }
    (args.output / "input_manifest.json").write_text(json.dumps(metadata, indent=2) + "\n")


if __name__ == "__main__":
    main()
