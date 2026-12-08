"""Recreate the two 64-point estimates used in the SURE 2027 recruiting slides."""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Wedge
from scipy.stats import qmc


def main():
    # Seed each generator so the website and slides always show the same experiment.
    random_points = np.random.default_rng(2027).random((64, 2))
    sobol_points = qmc.Sobol(d=2, scramble=True, seed=2027).random_base2(6)
    samples = [("Independent random points", random_points),
               ("Scrambled Sobol’ points", sobol_points)]

    paper, ink, teal = "#F9F6EE", "#172E40", "#006F71"
    mpl.rcParams.update({"font.family": "DejaVu Sans", "text.color": ink,
                         "pdf.fonttype": 42})
    figure, axes = plt.subplots(1, 2, figsize=(7.5, 3.1))
    figure.patch.set_facecolor(paper)
    figure.subplots_adjust(left=0.035, right=0.965, bottom=0.18, top=0.84, wspace=0.12)

    for axis, (name, points) in zip(axes, samples):
        inside = np.sum(points ** 2, axis=1) <= 1
        axis.set(xlim=(0, 1), ylim=(0, 1), aspect="equal", xticks=[], yticks=[])
        axis.set_facecolor(paper)
        axis.add_patch(Wedge((0, 0), 1, 0, 90, color="#D8ECE3", zorder=0))
        theta = np.linspace(0, np.pi / 2, 256)
        axis.plot(np.cos(theta), np.sin(theta), color=teal, linewidth=1.5)
        axis.scatter(*points[inside].T, s=14, facecolor=teal, edgecolors="none")
        axis.scatter(*points[~inside].T, s=13, facecolor=paper, edgecolors=ink, linewidth=0.8)
        for spine in axis.spines.values():
            spine.set_color("#7A918D")
            spine.set_linewidth(0.8)
        axis.set_title(name, fontsize=13, fontweight="bold", pad=7)
        count = int(inside.sum())
        axis.set_xlabel(f"{count} / {len(points)} ≈ {count / len(points):.3f}", fontsize=14,
                        color=ink, labelpad=7)

    directory = Path(__file__).resolve().parents[1] / "assets"
    figure.savefig(directory / "sampling-comparison.png", dpi=220)
    plt.close(figure)


if __name__ == "__main__":
    main()
