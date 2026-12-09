"""Plot the revised benchmark's incremental prediction and risk contrasts."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def interval(ax, value, bounds, y, color, marker):
    ax.plot(bounds, (y, y), color=color, linewidth=1.6, solid_capstyle="round")
    ax.plot(value, y, marker=marker, markersize=6.4, color=color, linestyle="none")


def run(folder):
    results = json.loads((folder / "results.json").read_text())
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 9, "text.color": "#152831",
        "axes.labelcolor": "#152831", "xtick.color": "#445a64", "ytick.color": "#152831",
        "svg.hashsalt": "donk-capture-controls", "axes.axisbelow": True,
    })
    fig, (prediction, effect) = plt.subplots(1, 2, figsize=(11.8, 4.65))
    fig.subplots_adjust(left=.184, right=.985, bottom=.268, top=.79, wspace=.55)
    fig.text(.028, .951, "Round-end facial actions under capture controls", size=16, weight="bold")
    fig.text(.028, .896, "CS2 broadcast facecams   ·   One player   ·   93 archived rounds across 45 series",
             size=9, color="#445a64")
    blue, amber, gray = "#18586d", "#a84d24", "#69777e"

    names = {
        "capture_plus_legacy_image": "Capture + legacy image",
        "capture_plus_stabilized_residual": "Capture + aligned residual",
        "capture_plus_stabilized": "Capture + residual + shift",
        "capture_stabilized_plus_pre_round": "Above + pre-round context",
    }
    for i, key in enumerate(names):
        for cohort, offset, color, marker in (
            ("expanded", -.13, blue, "o"), ("max_half_second", .13, amber, "D")
        ):
            row = results["models"][cohort]["match_id"]["metrics"][key]["average_precision_delta_vs_capture"]
            interval(prediction, row["value"], row["ci_95_fixed_predictions"], i + offset, color, marker)
    prediction.set(yticks=list(range(len(names))), yticklabels=list(names.values()), ylim=(3.5, -.5),
                   xlim=(-.405, .8), xlabel="Average precision difference vs. capture only")
    prediction.set_title("A   Incremental prediction", loc="left", weight="bold", pad=12)
    fig.legend(handles=[
        Line2D([], [], color=blue, marker="o", label="All readable (7/79)"),
        Line2D([], [], color=amber, marker="D", label="Gap ≤ 0.50 s (4/64)"),
    ], loc="lower left", bbox_to_anchor=(.177, .108), frameon=False, ncol=2, handlelength=1.2,
        columnspacing=1.0, prop={"size": 8})

    names = {
        "all": "All rounds",
        "max_half_second": "Gap ≤ 0.50 s",
        "max_quarter_second": "Gap ≤ 0.25 s †",
        "survivors": "Survived to settlement",
        "survivors_max_half_second": "Survived, gap ≤ 0.50 s †",
    }
    for i, key in enumerate(names):
        row = results["risk_sensitivity"][key]["outcome_contrasts"]["any_change"]
        interval(effect, 100 * row["difference_yes_minus_no"], [100 * n for n in row["ci_95_cluster"]],
                 i, gray if row["zero_observed_changes_in_an_arm"] else blue, "o")
    effect.set(yticks=list(range(len(names))), yticklabels=list(names.values()), ylim=(4.5, -.5),
               xlim=(-19, 32), xlabel="Loss minus win (percentage points)")
    effect.set_title("B   Change in head or mouth", loc="left", weight="bold", pad=12)
    for ax in (prediction, effect):
        ax.axvline(0, color="#69777e", linewidth=.9, linestyle=(0, (3, 3)))
        ax.grid(axis="x", color="#e2e8eb", linewidth=.7)
        ax.tick_params(axis="y", length=0, pad=6)
        ax.tick_params(axis="x", length=3)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color("#bcc9cd")
    fig.text(.028, .073, "Points and 95% series bootstrap intervals. A uses fixed held-out predictions. Window gaps span the two scored frames.",
             size=8, color="#445a64")
    fig.text(.028, .027, "† One arm had no observed changes. Its percentile bootstrap cannot represent unseen positive outcomes.",
             size=8, color="#445a64")
    fig.savefig(folder / "capture_control_figure.png", dpi=250, metadata={"Software": "Matplotlib"})
    svg = folder / "capture_control_figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    run(**vars(parser.parse_args()))
