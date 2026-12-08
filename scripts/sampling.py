"""Reproduce three panels from Fred Hickernell's November 2026 sampling talk.

Original figure and notebook: https://github.com/fjhickernell/StrategicSamplingColloquium/tree/5d7519fd7d5b75611a938158cc3f7f66e6b14229
Run with Python, NumPy, Matplotlib, and QMCPy 2.4.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import qmcpy as qp


def main():
    # Same 64 six-dimensional points and randomizations as the talk notebook.
    n, d, seed = 64, 6, 565
    grid = np.array([[0.25 + 0.5 * ((i >> j) & 1) for j in range(d)] for i in range(n)])
    iid = qp.IIDStdUniform(d, seed=seed).gen_samples(n)
    sobol = qp.DigitalNetB2(d, randomize="LMS DS", seed=seed).gen_samples(n)
    assert np.unique(grid[:, :2], axis=0).shape[0] == 4

    paper, ink = "#FFFFFF", "#333333"
    fig, axes = plt.subplots(1, 3, figsize=(10.4, 3.65), layout="constrained")
    fig.patch.set_facecolor(paper)
    series = [("Regular grid", grid), ("IID random points", iid), ("Sobol′ (low discrepancy)", sobol)]
    for ax, (label, points) in zip(axes, series):
        ax.set_facecolor(paper)
        ax.set(xlim=(0, 1), ylim=(0, 1), aspect="equal",
               xticks=[0, 0.5, 1], yticks=[0, 0.5, 1])
        ax.set_xticklabels(["0", "0.5", "1"])
        ax.set_yticklabels(["0", "0.5", "1"])
        ax.set_axisbelow(True)
        ax.grid(color="#CFD4D0", linewidth=0.6)
        ax.scatter(points[:, 0], points[:, 1], s=23, color="#205B9F", alpha=0.78,
                   edgecolors="none")
        for spine in ax.spines.values():
            spine.set_color("#718285")
            spine.set_linewidth(0.8)
        ax.tick_params(labelsize=12, colors=ink, pad=2)
        ax.set_title(label, fontsize=15, fontweight="normal", color=ink, pad=6)
        ax.set_xlabel(r"$x_1$", math_fontfamily="cm", fontsize=15, color=ink, labelpad=0)
        ax.set_ylabel(r"$x_2$", math_fontfamily="cm", fontsize=15, color=ink, labelpad=0)
    fig.savefig(Path(__file__).resolve().parents[1] / "assets" / "sampling-comparison.png", dpi=210)
    plt.close(fig)


if __name__ == "__main__":
    main()
