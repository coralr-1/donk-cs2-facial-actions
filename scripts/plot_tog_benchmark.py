"""Render three audit panels from the frozen benchmark results."""

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, MultipleLocator
import numpy as np


def plot(result, output):
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 9, "axes.spines.right": False,
        "axes.spines.top": False, "axes.labelcolor": "#24313B", "text.color": "#24313B",
        "xtick.color": "#334553", "ytick.color": "#334553", "svg.hashsalt": "donk-round-end-2026-12-09",
    })
    blue, teal, purple, gray = "#18558A", "#007667", "#705096", "#79909E"
    fig, panels = plt.subplots(1, 3, figsize=(13.2, 4.65), layout="constrained")

    ax = panels[0]
    ax.set_title("A   Demo sampling coverage", loc="left", weight="bold", pad=15)
    coverage = result["sampling_frame_audit"]["all_100_series"]["won_by_survived"]
    strata = ["win_survived", "win_died", "loss_survived", "loss_died"]
    labels = ["Win · survived", "Win · died", "Loss · survived", "Loss · died"]
    for i, key in enumerate(strata):
        cell = coverage[key]
        ax.barh(i, cell["coverage"], color=(blue if i < 2 else teal), height=.52)
        ax.text(cell["coverage"] + .0013, i, f'{cell["selected"]}/{cell["demo_rounds"]:,}', va="center")
    ax.set(yticks=range(4), yticklabels=labels, xlim=(0, .057), ylim=(3.6, -.65))
    ax.xaxis.set_major_locator(MultipleLocator(.01))
    ax.xaxis.set_major_formatter(PercentFormatter(1, 0))
    ax.set_xlabel("Share represented in expanded cohort")

    ax = panels[1]
    ax.set_title("B   Loss minus win risk difference", loc="left", weight="bold", pad=15)
    strict = result["strict_exact_analysis"]["any_change"]
    expanded = result["cohorts"]["expanded"]["outcome_contrasts"]["any_change"]
    prefer = result["cohorts"]["sequence_priority"]["outcome_contrasts"]["any_change"]
    cross = result["cohorts"]["cross_half_sensitivity"]["outcome_contrasts"]["any_change"]
    vals = [(strict["risk_difference_loss_minus_win"], strict["conservative_ci_95"])]
    vals.extend((cohort["difference_yes_minus_no"], cohort["ci_95_cluster"])
                for cohort in (expanded, prefer, cross))
    ax.axvline(0, color=gray, linestyle="--", linewidth=1)
    for i, (value, bounds) in enumerate(vals):
        ax.hlines(i, *bounds, color=teal, linewidth=1.6)
        ax.plot(value, i, "o", color=teal, markersize=5)
    ax.set(yticks=range(4), yticklabels=["Matched", "Expanded", "Sequence priority", "Cross-half sensitivity"],
           ylim=(3.6, -.65), xlim=(-.75, .58))
    ax.xaxis.set_major_locator(MultipleLocator(.25))
    ax.xaxis.set_major_formatter(PercentFormatter(1, 0, symbol=""))
    ax.set_xlabel("Difference in percentage points")

    ax = panels[2]
    ax.set_title("C   Held-out series prediction", loc="left", weight="bold", pad=15)
    models = result["baselines"]["match_id"]["metrics"]
    keys = ["vision_only", "fusion_at_settlement", "capture_only", "context_pre_round", "context_at_settlement"]
    labels = ["Face motion", "Face + game context", "Capture metadata", "Pre-round context", "Settlement context"]
    reference = models["prevalence"]["average_precision"]["value"]
    ax.axvline(reference, color=gray, linestyle="--", linewidth=1, label="Prevalence")
    for i, key in enumerate(keys):
        score = models[key]["average_precision"]
        ax.hlines(i, *score["ci_95_conditional_on_predictions"], color=purple, linewidth=1.6)
        ax.plot(score["value"], i, "o", color=purple, markersize=5)
    ax.set(yticks=range(5), yticklabels=labels, xlim=(0, 1), ylim=(4.65, -.65))
    ax.xaxis.set_major_locator(MultipleLocator(.25))
    ax.set_xlabel("Average precision")
    ax.legend(loc="lower right", frameon=False, fontsize=8)
    for ax in panels:
        ax.grid(axis="x", linestyle=":", color="#CAD2D9", linewidth=.7)
        ax.set_axisbelow(True)
        ax.tick_params(axis="both", length=0)
    fig.savefig(output / "benchmark_figure.png", dpi=210)
    svg = output / "benchmark_figure.svg"
    fig.savefig(svg, metadata={"Date": None})
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    path = parser.parse_args().folder
    plot(json.loads((path / "results.json").read_text()), path)
