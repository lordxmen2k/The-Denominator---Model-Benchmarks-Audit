#!/usr/bin/env python3
"""
Computed figures for "The Quantum Ledger".

Every figure is drawn from numbers that appear in the book, and every
number that is derived rather than measured is labelled as such.

  fig_compare    the two 2026 records on one axis: measured points and
                 fitted laws, and what the laws predict beyond the data
  fig_cost       physical qubits per logical qubit against distance, for
                 the surface code and the colour code
  fig_budget     the distance an error budget demands, on both routes
  fig_decoder    the classical decoding cost against the quantum one,
                 with the exponents fitted from the published table
  fig_roadmap    physical qubits per logical qubit implied by the
                 published roadmaps

Output: vector PDF into ../figures/ at the book's text width.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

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
    "axes.labelcolor": TXTDIM,
    "xtick.color": TXTDIM,
    "ytick.color": TXTDIM,
    "axes.edgecolor": EDGE,
    "grid.color": EDGE,
    "font.family": "DejaVu Sans",
    "font.size": 7.4,
    "axes.titlesize": 8.4,
    "axes.titleweight": "bold",
    "axes.titlecolor": TXT,
    "figure.dpi": 200,
    "pdf.fonttype": 42,
    "legend.frameon": False,
})

# --- the record, from arXiv:2610.24077 ------------------------------------
LER = {3: 5.5e-4, 5: 3.8e-5, 7: 5.0e-6}
LAM_Q = 12.0
# --- and from arXiv:2408.13687 --------------------------------------------
EPS_G = 1.43e-3
LAM_G = 2.14
# --- the cost laws ---------------------------------------------------------
COST_SURFACE = lambda d: 2 * d ** 2 - 1
COST_COLOUR = lambda d: (3 * d ** 2 - 1) / 2


def save(fig, name):
    p = FIG / name
    fig.savefig(p, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("wrote", p)


def style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linewidth=0.5, alpha=0.55)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------
def fig_compare():
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    style(ax)

    d = np.linspace(3, 40, 300)
    q = np.array([LER[7] * LAM_Q ** ((7 - x) / 2) for x in d])
    g = np.array([EPS_G * LAM_G ** ((7 - x) / 2) for x in d])

    ax.plot(d, g, color=AMBER, lw=1.6, ls=(0, (5, 3)),
            label="Google, surface code, fitted  $\\Lambda = 2.14$")
    ax.plot(d, q, color=ACCENT, lw=1.6,
            label="Quantinuum, colour code, fitted  $\\Lambda = 12$")
    ax.plot([3, 5, 7], [LER[3], LER[5], LER[7]], "o", ms=4.6,
            color=ACCENT, mec=BG, mew=1.0, zorder=5)
    ax.plot([7], [LER[7]], "o", ms=8.0, mfc="none", mec=ACCENT, mew=1.4,
            zorder=6)

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(2.7, 42)
    ax.set_ylim(1e-8, 3e-2)
    ax.set_xticks([3, 5, 7, 10, 15, 20, 30, 40])
    ax.set_xticklabels(["3", "5", "7", "10", "15", "20", "30", "40"])
    ax.set_xlabel("code distance  $d$")
    ax.set_ylabel("logical error per round")
    ax.set_title("The two records on one axis")
    ax.legend(loc="lower left", fontsize=6.6, labelspacing=0.45)
    ax.text(0.985, 0.965, "$\\circ$ measured", transform=ax.transAxes,
            ha="right", va="top", fontsize=6.8, color=ACCENT)
    save(fig, "fig_compare.pdf")


# ---------------------------------------------------------------------------
def fig_cost():
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    style(ax)

    d = np.linspace(3, 130, 400)
    ax.plot(d, COST_SURFACE(d), color=AMBER, lw=1.6,
            label="surface code  $2d^{2}-1$")
    ax.plot(d, COST_COLOUR(d), color=ACCENT, lw=1.6,
            label="colour code  $(3d^{2}-1)/2$")

    ax.plot([7], [COST_SURFACE(7)], "o", ms=5.0, color=AMBER, mec=BG,
            mew=1.0, zorder=5)
    ax.plot([7], [COST_COLOUR(7)], "o", ms=5.0, color=ACCENT, mec=BG,
            mew=1.0, zorder=5)
    ax.plot([117], [COST_SURFACE(117)], "o", ms=5.0, color=AMBER, mec=BG,
            mew=1.0, zorder=5)
    ax.plot([37], [COST_COLOUR(37)], "o", ms=5.0, color=ACCENT, mec=BG,
            mew=1.0, zorder=5)

    ax.annotate("$d=7$\n97", (7, COST_SURFACE(7)), textcoords="offset points",
                xytext=(-6, 7), ha="right", fontsize=6.6, color=AMBER)
    ax.annotate("$d=7$\n73", (7, COST_COLOUR(7)), textcoords="offset points",
                xytext=(-6, -16), ha="right", fontsize=6.6, color=ACCENT)
    ax.annotate("$d=117$\n27,377", (117, COST_SURFACE(117)),
                textcoords="offset points", xytext=(-5, 6), ha="right",
                fontsize=6.6, color=AMBER)
    ax.annotate("$d=37$\n2,053", (37, COST_COLOUR(37)),
                textcoords="offset points", xytext=(-5, -15), ha="right",
                fontsize=6.6, color=ACCENT)

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(2.7, 140)
    ax.set_ylim(9, 60000)
    ax.set_xlabel("code distance  $d$")
    ax.set_ylabel("physical qubits per logical qubit")
    ax.set_title("The denominator")
    ax.legend(loc="upper left", fontsize=6.8)
    save(fig, "fig_cost.pdf")


# ---------------------------------------------------------------------------
def fig_budget():
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    style(ax)

    eps = np.logspace(-8, -24, 200)
    dq = np.array([7 + 2 * np.log(LER[7] / e) / np.log(LAM_Q) for e in eps])
    dg = np.array([7 + 2 * np.log(EPS_G / e) / np.log(LAM_G) for e in eps])

    ax.plot(eps, dq, color=ACCENT, lw=1.6,
            label="colour code  $\\Lambda = 12$")
    ax.plot(eps, dg, color=AMBER, lw=1.6,
            label="surface code  $\\Lambda = 2.14$")
    ax.axvline(1e-21, color=TXTDIM, lw=0.8, ls=(0, (2, 3)))
    ax.text(1e-21 * 1.35, 14, "$10^{-21}$", fontsize=6.8, color=TXTDIM,
            rotation=90, va="bottom")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1e-24, 1e-8)
    ax.set_ylim(3, 200)
    ax.set_xlabel("per-operation error budget  $\\epsilon$")
    ax.set_ylabel("distance required")
    ax.set_title("What a budget demands")
    ax.legend(loc="upper left", fontsize=6.8)
    save(fig, "fig_budget.pdf")


# ---------------------------------------------------------------------------
def fig_decoder():
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    style(ax)

    d = np.array([3, 5, 7, 9, 11], dtype=float)
    detectors = np.array([24.0, 62.0, 120.0, 240.0, 1320.0])
    qubits = np.array([9.0, 25.0, 49.0, 81.0, 121.0])

    # fit the exponents to the published table (d=3 and d=11)
    a_det = np.log(detectors[-1] / detectors[0]) / np.log(d[-1] / d[0])
    a_q = np.log(qubits[-1] / qubits[0]) / np.log(d[-1] / d[0])

    dd = np.linspace(3, 11, 100)
    ax.plot(dd, detectors[0] * (dd / 3) ** a_det, color=ACCENT, lw=1.6)
    ax.plot(dd, qubits[0] * (dd / 3) ** a_q, color=AMBER, lw=1.6)
    ax.plot(d, detectors, "o", ms=4.4, color=ACCENT, mec=BG, mew=1.0,
            zorder=5)
    ax.plot(d, qubits, "s", ms=4.0, color=AMBER, mec=BG, mew=1.0, zorder=5)

    ax.text(6.0, 640, "detectors, $\\propto d^{%.2f}$" % a_det,
            fontsize=7.0, color=ACCENT)
    ax.text(6.0, 46, "data qubits, $\\propto d^{%.2f}$" % a_q,
            fontsize=7.0, color=AMBER)

    ax.set_yscale("log")
    ax.set_xlim(2.6, 11.6)
    ax.set_ylim(5, 4000)
    ax.set_xlabel("code distance  $d$")
    ax.set_ylabel("count")
    ax.set_title("The classical side grows faster")
    save(fig, "fig_decoder.pdf")


# ---------------------------------------------------------------------------
def fig_roadmap():
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    style(ax)

    rows = [
        ("QuEra 2024", 256, 10, "secondary"),
        ("QuEra 2025", 3000, 30, "secondary"),
        ("QuEra 2026", 10000, 100, "secondary"),
        ("IBM Blue Jay 2033", 100000, 2000, "primary"),
    ]
    names = [r[0] for r in rows]
    per = [r[1] / r[2] for r in rows]
    y = np.arange(len(rows))[::-1]

    ax.barh(y, per, height=0.42, color=ACCENTDIM, edgecolor=ACCENT,
            linewidth=0.8)
    ax.axvline(73, color=ACCENT, lw=1.2, ls=(0, (4, 3)))
    ax.axvline(97, color=AMBER, lw=1.2, ls=(0, (4, 3)))
    ax.text(75, 3.62, "colour code, $d=7$  (73)", fontsize=6.4, color=ACCENT)
    ax.text(99, 3.32, "surface code, $d=7$  (97)", fontsize=6.4, color=AMBER)

    for yy, v in zip(y, per):
        ax.text(v + 2.2, yy, "%.0f" % v, va="center", fontsize=7.0, color=TXT)

    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=7.0)
    ax.set_xlim(0, 120)
    ax.set_xlabel("physical qubits per logical qubit  (implied)")
    ax.set_title("What the roadmaps imply")
    save(fig, "fig_roadmap.pdf")


if __name__ == "__main__":
    fig_compare()
    fig_cost()
    fig_budget()
    fig_decoder()
    fig_roadmap()
