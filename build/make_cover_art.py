#!/usr/bin/env python3
"""
Cover plates for "The Denominator".

The cover style was drawn at random from the house pool and came up
cyberpunk neon on the redraw (the first draw was vaporwave, which clashed
with the subject; both draws are recorded in research/cover_draw.json).

Executed as instrumentation rather than retro-futurism: a black ground, a
cold grid, and neon marks. The hero of the front plate is the book's own
image -- the five hundred instances of SWE-bench Verified divided into the
285 that every leading system solved, the 51 that none of them solved,
and the 164 that still discriminate. The back plate is the effective-size
ladder and the resolution budget.

Both plates are 6 x 9 in at 300 DPI (1800 x 2700 px), written as PNG.
The legibility scrim is baked into the plate, so the cover documents
carry no arithmetic and no vector rectangles.
"""
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)
DPI = 300

GROUND = "#05070C"
PANEL = "#0E1520"
GRID = "#151E2B"
ACCENT = "#00E5FF"          # the discriminating instances
ACCENT2 = "#FF2E88"         # the accent rule
DIM = "#1A2330"             # solved by all
DEEP = "#12324F"             # solved by none
TXT = "#E8F6FF"
TXTDIM = "#7A8AA3"


def ground():
    fig = plt.figure(figsize=(6, 9), dpi=DPI, facecolor=GROUND)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 9)
    ax.axis("off")
    for x in np.arange(0.25, 6, 0.25):
        ax.plot([x, x], [0, 9], color=GRID, lw=0.35, zorder=0)
    for y in np.arange(0.25, 9, 0.25):
        ax.plot([0, 6], [y, y], color=GRID, lw=0.35, zorder=0)
    return fig, ax


def veil(ax, y0, y1, alpha):
    from matplotlib.patches import Polygon
    ax.add_patch(Polygon([[0, y0], [6, y0], [6, y1], [0, y1]],
                         closed=True, facecolor=GROUND, alpha=alpha,
                         edgecolor="none", zorder=8))


def save(fig, name):
    p = FIG / name
    fig.savefig(p, dpi=DPI, facecolor=GROUND)
    plt.close(fig)
    print("wrote", p)


# ---------------------------------------------------------------------------
def front_plate():
    """The five hundred instances, divided three ways."""
    fig, ax = ground()

    cols, rows = 25, 20
    solved_all, solved_none, discriminating = 285, 51, 164
    assert solved_all + solved_none + discriminating == cols * rows

    # the placement is schematic, but the counts are the published ones:
    # 285 shared successes, 51 shared failures, 164 discriminating.
    order = (["d"] * discriminating + ["n"] * solved_none
             + ["a"] * solved_all)
    rng = np.random.default_rng(11)
    # the discriminating block reads as the bright band across the top,
    # so the eye finds the number that matters without being told which
    # is which
    order = np.array(order)
    for i in range(cols * rows):
        r, c = divmod(i, cols)
        kind = order[i]
        x = 0.62 + c * 0.196
        y = 3.02 + (rows - 1 - r) * 0.111
        if kind == "d":
            col, sz, edge = ACCENT, 0.052, None
        elif kind == "n":
            col, sz, edge = DEEP, 0.052, None
        else:
            col, sz, edge = DIM, 0.040, None
        ax.add_patch(plt.Rectangle((x, y), sz, sz * 0.82, facecolor=col,
                                   edgecolor=edge, linewidth=0.4, zorder=4))

    # a leader rule and the three counts, set as an instrument readout
    ax.plot([0.62, 5.42], [2.80, 2.80], color=ACCENT2, lw=1.4, zorder=5)
    ax.text(0.62, 2.70, "285 solved by all", color=DIM, fontsize=8.0,
            va="top", zorder=6, weight="bold")
    ax.text(2.10, 2.70, "51 solved by none", color=DEEP, fontsize=8.0,
            va="top", zorder=6, weight="bold")
    ax.text(3.62, 2.70, "164 that discriminate", color=ACCENT, fontsize=8.0,
            va="top", zorder=6, weight="bold")

    ax.text(0.62, 2.44, "instances of SWE-bench Verified", color=TXTDIM,
            fontsize=7.2, va="top", zorder=6)

    # the empty band across the bottom, where the credits go
    veil(ax, 0.0, 2.18, 0.92)
    # and the quiet band across the top, where the title goes
    veil(ax, 5.62, 9.0, 0.86)
    save(fig, "cover_front_art.png")


# ---------------------------------------------------------------------------
def back_plate():
    """The effective-size ladder, and the budget it implies."""
    fig, ax = ground()

    x0, x1 = 0.90, 5.45
    y0, y1 = 2.05, 4.25

    def px(i):
        return x0 + i * (x1 - x0) / 5.0

    def py(v):
        return y0 + v * (y1 - y0)

    labels = ["all\n134", "50", "20", "10", "5", "2"]
    values = [0.94, 0.64, 0.42, 0.33, 0.21, 0.07]

    for i, (lab, v) in enumerate(zip(labels, values)):
        col = ACCENT if v >= 0.5 else ACCENT2
        ax.add_patch(plt.Rectangle((px(i) - 0.20, y0), 0.40, py(v) - y0,
                                   facecolor=col, edgecolor="none",
                                   alpha=0.88, zorder=4))
        ax.text(px(i), py(v) + 0.09, "%.2f" % v, ha="center", va="bottom",
                color=col, fontsize=8.0, weight="bold", zorder=6)
        ax.text(px(i), y0 - 0.12, lab, ha="center", va="top",
                color=TXTDIM, fontsize=7.0, linespacing=1.35, zorder=6)

    ax.plot([x0 - 0.42, x1 + 0.42], [y0, y0], color=GRID, lw=1.0, zorder=3)
    ax.text(x0 - 0.42, y1 + 0.16, "effective size of a comparison",
            color=TXT, fontsize=8.4, va="bottom", zorder=6)
    # the axis caption sits on the title's own line, right-aligned, so
    # that it cannot run into the value label over the tallest bar
    ax.text(x1 + 0.42, y1 + 0.16, "n$_{eff}$/n   against   comparison set",
            color=TXTDIM, fontsize=7.0, va="bottom", ha="right", zorder=6)

    # the budget, as a second instrument reading
    ax.plot([x0 - 0.42, x1 + 0.42], [1.72, 1.72], color=GRID, lw=1.0,
            zorder=3)
    ax.text(x0 - 0.42, 1.58, "500", color=TXT, fontsize=11.0, weight="bold",
            va="top", zorder=6)
    ax.text(x0 + 0.28, 1.60, "instances in the benchmark", color=TXTDIM,
            fontsize=7.2, va="top", zorder=6)
    ax.text(x1 - 0.60, 1.58, "734,000", color=ACCENT2, fontsize=11.0,
            weight="bold", va="top", ha="right", zorder=6)
    ax.text(x1 + 0.42, 1.60, "instances needed", color=TXTDIM, fontsize=7.2,
            va="top", ha="right", zorder=6)

    veil(ax, 0.0, 1.30, 0.94)
    veil(ax, 4.62, 9.0, 0.90)
    save(fig, "cover_back_art.png")


if __name__ == "__main__":
    front_plate()
    back_plate()
