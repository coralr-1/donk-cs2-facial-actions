"""Measure registered crop differences and negative controls for the TOG reanalysis."""

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

from analyze_blind_round_end import read_rows
from analyze_sequence_followup import digest
from prepare_tog_benchmark import BASE, open_endpoints, write_jsonl

STABILIZED = ("registered_rmse", "registered_top_rmse", "registered_bottom_rmse", "registered_gradient_mad")
STABILIZED_WITH_SHIFT = STABILIZED + ("estimated_shift_px",)
SHORT_GAP = .5
NEIGHBOR_GAP = (.07, .10)
LIMIT = 3


def gray(image):
    small = image.convert("L").resize((48, 48), Image.Resampling.BILINEAR)
    return np.asarray(small, dtype=np.float64) / 255


def normalize(image):
    return (image - image.mean()) / max(image.std(), 1 / 255)


def crop(image, dy, dx, slices):
    y0, y1, x0, x1 = slices
    return image[y0 + dy:y1 + dy, x0 + dx:x1 + dx]


def rms(residual):
    return float(np.sqrt(np.mean(np.square(residual))))


def residuals(before, after):
    a, b = normalize(before), normalize(after)
    anchor = (7, 24, 8, 40)
    candidate = range(-LIMIT, LIMIT + 1)
    ref = crop(a, 0, 0, anchor)
    _, _, dy, dx = min(
        (rms(crop(b, dy, dx, anchor) - ref), abs(dy) + abs(dx), dy, dx)
        for dy in candidate for dx in candidate
    )
    interior = (5, 43, 5, 43)
    ar, br = crop(a, 0, 0, interior), crop(b, dy, dx, interior)
    difference = br - ar
    grad = np.mean([np.mean(np.abs(np.diff(br, axis=d) - np.diff(ar, axis=d))) for d in (0, 1)])
    return {
        "gray_mad": float(np.mean(np.abs(before - after))),
        "normalized_rmse": rms(crop(b, 0, 0, interior) - ar),
        "registered_rmse": rms(difference),
        "registered_top_rmse": rms(difference[:19]),
        "registered_bottom_rmse": rms(difference[19:]),
        "registered_gradient_mad": float(grad),
        "estimated_shift_px": float(np.hypot(dy, dx)),
        "shift_y": dy, "shift_x": dx,
    }


def shifted(image, dy, dx):
    padded = np.pad(image, LIMIT, mode="reflect")
    return padded[LIMIT - dy:LIMIT - dy + 48, LIMIT - dx:LIMIT - dx + 48]


def perturbations(image):
    strength = np.zeros((48, 48))
    strength[30:44] = (np.hanning(14)[:, None] * np.hanning(48)[None, :])
    return {
        "brightness_only": .72 * image + .14,
        "translation_only": shifted(image, dy=2, dx=-2),
        "local_lower_crop_motion": image * (1 - strength) + shifted(image, dy=3, dx=0) * strength,
    }


def checked_frame(root, batch, frame):
    path = root / "experiments" / batch / "masked_frames" / f"{frame['frame_id']}.png"
    if digest(path) != frame["masked_sha256"]:
        raise ValueError(f"Image hash mismatch for {path.name}")
    with Image.open(path) as image:
        return gray(image)


def sequence_rows(root, batch):
    folder = root / "experiments" / batch
    source_path = folder / "sequence_key.jsonl"
    if json.loads((folder / "source_freeze.json").read_text())["sequence_key_sha256"] != digest(source_path):
        raise ValueError(f"Changed frozen sequence key at {batch}")
    return read_rows(source_path, lambda row: row["sequence_id"])


def neighboring_comparison(root, row, keys):
    seq = keys[row["sample_id"]]
    pre = seq["before"][-2:]
    post = seq["after"][:2]
    selected = pre + post
    gaps = [b["time_s"] - a["time_s"] for a, b in zip(selected, selected[1:])]
    if not all(NEIGHBOR_GAP[0] <= gap <= NEIGHBOR_GAP[1] for gap in gaps):
        return None
    if row["masked_sha256"] != [selected[1]["masked_sha256"], selected[2]["masked_sha256"]]:
        raise ValueError("Held-out comparison endpoints and archived ledger disagree")
    images = [checked_frame(root, row["batch"], frame) for frame in selected]
    return {
        "observation_id": row["observation_id"], "match_id": row["match_id"],
        "map_uid": row["map_uid"], "real_round": row["real_round"], "strict": row["strict"],
        "won": row["won"], "any_change": row["any_change"], "gaps_s": gaps,
        "frames": [{key: frame[key] for key in ("frame_id", "time_s", "masked_sha256")} for frame in selected],
        "differences": {
            name: residuals(a, b)
            for name, a, b in zip(("pre_neighbor", "settlement", "post_neighbor"), images, images[1:])
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("baseline", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    metadata = json.loads((args.baseline / "input_manifest.json").read_text())
    for name in ("round_labels.jsonl", "image_features.jsonl"):
        if digest(args.baseline / name) != metadata["public_dataset_sha256"][name]:
            raise ValueError(f"Original benchmark {name} has changed")
    rows = list(read_rows(args.baseline / "round_labels.jsonl", lambda row: row["observation_id"]).values())
    features, synthetic, neighbors = [], [], []
    source_keys = {name: sequence_rows(args.root, name) for name in sorted(
        {row["batch"] for row in rows if row["batch"] != BASE}
    )}
    for row in rows:
        a, b = map(gray, open_endpoints(args.root, row))
        key = {"observation_id": row["observation_id"], "masked_sha256": row["masked_sha256"]}
        features.append({**key, **residuals(a, b)})
        if row["expanded"]:
            synthetic.append({
                **key, "match_id": row["match_id"], "source_image_sha256": row["masked_sha256"][0],
                "differences": {name: residuals(a, control) for name, control in perturbations(a).items()},
            })
        if row["strict"] or (row["cross_half_sensitivity"] and not row["expanded"]):
            control = neighboring_comparison(args.root, row, source_keys[row["batch"]])
            if control is not None:
                neighbors.append(control)
    paths = {
        "stabilized_features.jsonl": features,
        "synthetic_checks.jsonl": synthetic,
        "sequence_checks.jsonl": neighbors,
    }
    for name, records in paths.items():
        write_jsonl(args.output / name, records)
    manifest = {
        "prior_benchmark_sha256": {
            name: digest(args.baseline / name) for name in (
                "input_manifest.json", "round_labels.jsonl", "image_features.jsonl", "results.json",
            )
        },
        "reanalysis_inputs": {
            name: {"sha256": digest(args.output / name), "rows": len(records)}
            for name, records in paths.items()
        },
    }
    (args.output / "input_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
