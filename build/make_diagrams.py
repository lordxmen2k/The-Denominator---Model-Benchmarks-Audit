#!/usr/bin/env python3
"""
Schematic diagrams for "The Quantum Ledger".

  fig_syndrome   the three-qubit code, its two parity checks, and the
                 four syndromes they can report
  fig_distance   a surface-code patch and an error chain, showing what
                 the code distance counts
  fig_stages     DARPA's three stages and who is in them
  fig_ledger     the book's central picture: numerator and denominator
                 for the two 2026 records, side by side

Output: vector PDF into ../figures/ at the book's text width.

The coordinate space is 0..100 in x and 0..Y in y, with
Y = 100 * height / width, so that one unit is the same physical length
in both directions and nothing can be laid out off the sheet.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

BG = "#0C1016"
PANEL = "#151D27"
EDGE = "#27333F"
ACCENT = "#8FD6C0"
ACCENTDIM = "#4C7D70"
AMBER = "#E0A458"
TXT = "#E6EBEF"
TXTDIM = "#8B9BA7"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": TXT,
    "font.family": "DejaVu Sans",
    "font.size": 7.2,
    "figure.dpi": 200,
    "pdf.fonttype": 42,
})


def save(fig, name):
    p = FIG / name
    fig.savefig(p, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("wrote", p)


def blank(w, h):
    """A sheet with square units: x in 0..100, y in 0..Y."""
    ymax = 100.0 * h / w
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 100)
    ax.set_ylim(0, ymax)
    ax.axis("off")
    return fig, ax, ymax


# ---------------------------------------------------------------------------
def fig_syndrome():
    fig, ax, Y = blank(4.6, 2.2)

    ax.text(50, Y - 2, "Two parity checks, four syndromes", ha="center",
            va="top", fontsize=8.4, color=TXT, weight="bold")

    y = Y - 16
    xs = [18, 50, 82]
    for i, x in enumerate(xs):
        ax.add_patch(Rectangle((x - 9, y - 8), 18, 16, facecolor=PANEL,
                               edgecolor=ACCENT, linewidth=1.2))
        ax.text(x, y, "$q_{%d}$" % (i + 1), ha="center", va="center",
                fontsize=8.6, color=TXT)
        ax.text(x, y - 12, "data", ha="center", va="top", fontsize=6.2,
                color=TXTDIM)

    for a, b, lab in ((0, 1, "$Z_{1}Z_{2}$"), (1, 2, "$Z_{2}Z_{3}$")):
        x1, x2 = xs[a], xs[b]
        ax.annotate("", xy=(x1 + 10, y + 11), xytext=(x2 - 10, y + 11),
                    arrowprops=dict(arrowstyle="<->", color=ACCENTDIM,
                                    lw=1.1), zorder=1)
        ax.text((x1 + x2) / 2, y + 12.5, lab, ha="center", va="bottom",
                fontsize=7.4, color=ACCENTDIM)

    ax.text(4, 21, "$s_1,\\ s_2$", ha="left", va="center", fontsize=7.4,
            color=TXTDIM)
    ax.text(26, 21, "meaning", ha="left", va="center", fontsize=7.4,
            color=TXTDIM)
    yy = 15.5
    for syn, mean in (("$+1,\\ +1$", "no error (or all three flipped)"),
                      ("$-1,\\ +1$", "$q_1$ flipped"),
                      ("$+1,\\ -1$", "$q_3$ flipped"),
                      ("$-1,\\ -1$", "$q_2$ flipped")):
        ax.text(4, yy, syn, ha="left", va="center", fontsize=7.4, color=TXT)
        ax.text(26, yy, mean, ha="left", va="center", fontsize=7.4,
                color=TXTDIM)
        yy -= 5.2
    save(fig, "fig_syndrome.pdf")


# ---------------------------------------------------------------------------
def fig_distance():
    fig, ax, Y = blank(4.6, 2.4)

    ax.text(50, Y - 2, "The distance counts what the syndrome misses",
            ha="center", va="top", fontsize=8.4, color=TXT, weight="bold")

    n = 5
    step = 8.2
    ox, oy = 13.0, 8.0
    for j in range(n):
        for i in range(n):
            if i < n - 1:
                ax.plot([ox + i * step, ox + (i + 1) * step],
                        [oy + j * step, oy + j * step],
                        color=EDGE, lw=0.7, zorder=1)
            if j < n - 1:
                ax.plot([ox + i * step, ox + i * step],
                        [oy + j * step, oy + (j + 1) * step],
                        color=EDGE, lw=0.7, zorder=1)

    chain = [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)]
    cx = [ox + i * step for i, j in chain]
    cy = [oy + j * step for i, j in chain]
    ax.plot(cx, cy, color=AMBER, lw=2.4, zorder=3, solid_capstyle="round")
    for x, y in zip(cx, cy):
        ax.add_patch(plt.Circle((x, y), 2.6, facecolor=AMBER, edgecolor=BG,
                                linewidth=0.8, zorder=4))

    ax.text(ox + 1.5 * step, oy + 3.2 * step, "an error chain of length $d$",
            ha="center", va="bottom", fontsize=7.2, color=AMBER)
    ax.text(99, 8, "no set of errors\nshorter than this\nis undetectable",
            ha="right", va="bottom", fontsize=6.8, color=TXTDIM,
            linespacing=1.5)
    save(fig, "fig_distance.pdf")


# ---------------------------------------------------------------------------
def fig_stages():
    fig, ax, Y = blank(4.6, 2.5)

    ax.text(50, Y - 2, "DARPA's Quantum Benchmarking Initiative",
            ha="center", va="top", fontsize=8.4, color=TXT, weight="bold")

    stages = [
        ("Stage A", "concept", ACCENTDIM,
         "Google Quantum AI,\nQuandela,\nand 18 more\n(April 2025)"),
        ("Stage B", "approach", AMBER,
         "Atom Computing, Diraq,\nIBM, IonQ, Nord Quantique,\n"
         "Photonic Inc, Quantinuum,\nQuantum Motion, QuEra,\n"
         "SQC, Xanadu"),
        ("Stage C", "construction", ACCENT,
         "Atom Computing, Diraq,\nIBM, IonQ, Microsoft,\nPsiQuantum"),
    ]

    w = 28.0
    x = 5.0
    top = Y - 9
    bot = 11.0
    for i, (name, sub, col, body) in enumerate(stages):
        ax.add_patch(Rectangle((x, bot), w, top - bot, facecolor=PANEL,
                               edgecolor=col, linewidth=1.1))
        ax.text(x + w / 2, top - 4, name, ha="center", va="center",
                fontsize=8.2, color=col, weight="bold")
        ax.text(x + w / 2, top - 9, sub, ha="center", va="center",
                fontsize=6.8, color=TXTDIM)
        ax.text(x + w / 2, top - 13.5, body, ha="center", va="top",
                fontsize=6.1, color=TXT, linespacing=1.45)
        if i < len(stages) - 1:
            ax.add_patch(FancyArrowPatch(
                (x + w + 0.8, (top + bot) / 2), (x + w + 4.2, (top + bot) / 2),
                arrowstyle="-|>", mutation_scale=7, color=TXTDIM, lw=0.9))
        x += w + 5.4

    ax.text(50, 7, "Stage C tests whether the design can be built as "
                   "intended.", ha="center", va="bottom", fontsize=6.8,
            color=TXTDIM)
    save(fig, "fig_stages.pdf")


# ---------------------------------------------------------------------------
def fig_ledger():
    fig, ax, Y = blank(4.6, 2.6)

    ax.text(50, Y - 2, "The ledger", ha="center", va="top", fontsize=8.6,
            color=TXT, weight="bold")

    cols = [
        (4.0, "Quantinuum\ncolour code", ACCENT,
         [("numerator", "$5\\times10^{-6}$ per round, $d=7$"),
          ("suppression factor", "$\\Lambda = 12$"),
          ("denominator", "73 physical qubits"),
          ("at a $10^{-21}$ budget", "$d=37$,  2,053 physical")]),
        (51.0, "Google\nsurface code", AMBER,
         [("numerator", "$1.43\\times10^{-3}$ per cycle, $d=7$"),
          ("suppression factor", "$\\Lambda = 2.14$"),
          ("denominator", "97 physical qubits"),
          ("at a $10^{-21}$ budget", "$d=117$,  27,377 physical")]),
    ]

    for x0, head, col, rows in cols:
        ax.text(x0, Y - 8, head, ha="left", va="top", fontsize=7.8, color=col,
                weight="bold", linespacing=1.4)
        yy = Y - 22
        for lab, val in rows:
            ax.text(x0, yy, lab, ha="left", va="center", fontsize=6.4,
                    color=TXTDIM)
            ax.text(x0, yy - 4.6, val, ha="left", va="center", fontsize=7.2,
                    color=TXT)
            yy -= 10.6

    ax.plot([50, 50], [4, Y - 8], color=EDGE, lw=0.8)
    save(fig, "fig_ledger.pdf")


if __name__ == "__main__":
    fig_syndrome()
    fig_distance()
    fig_stages()
    fig_ledger()
