#!/usr/bin/env python3
"""
Computed figures for "The Denominator".

Nine figures, every one computed from numbers that appear in the book's
source ledger. Nothing is drawn from a source that the book does not
cite.

  fig_ladder       the effective-size ladder on Verified and Lite
  fig_decomposition the 500-instance decomposition at the top ten and the
                   top two
  fig_nesting      observed coverage against the score-implied null
  fig_discordance  the one-instance gap against the sixty-one discordant
                   instances
  fig_ranges       the scaffold ranges against the leaderboard spread
  fig_funnel       the curation and audit funnel, 1,699 to 82
  fig_contamination the Anti-Hack score costs and the leak rates
  fig_budget       the instance budget for a given detectable gap
  fig_splits       the four splits, resolution against separability

Output: vector PDF into ../figures/ at the book's text width.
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


def save(fig, name):
    p = FIG / (name + ".pdf")
    fig.savefig(p, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    print("wrote", p)


def style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linewidth=0.5, alpha=0.55)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------
def fig_ladder():
    fig, ax = plt.subplots(figsize=(4.6, 2.6))
    style(ax)

    labels = ["all\n134", "top\n50", "top\n20", "top\n10", "top\n5", "top\n2"]
    verified = [0.94, 0.64, 0.42, 0.33, 0.21, 0.07]
    lite = [0.89, None, 0.72, 0.54, None, None]

    x = np.arange(len(labels))
    w = 0.38
    ax.bar(x - w / 2, verified, w, color=ACCENT, label="Verified, $n=500$")
    lx = [i for i, v in enumerate(lite) if v is not None]
    lv = [lite[i] for i in lx]
    ax.bar([i + w / 2 for i in lx], lv, w, color=AMBER,
           label="Lite, $n=299$")

    for i, v in enumerate(verified):
        ax.text(i - w / 2, v + 0.02, "%.2f" % v, ha="center", va="bottom",
                fontsize=6.6, color=ACCENT)
    for i in lx:
        ax.text(i + w / 2, lite[i] + 0.02, "%.2f" % lite[i], ha="center",
                va="bottom", fontsize=6.6, color=AMBER)

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("$n_{\\mathrm{eff}} / n$")
    ax.set_xlabel("comparison set")
    ax.set_title("The effective size of a comparison")
    ax.legend(loc="upper right", fontsize=6.8)
    save(fig, "fig_ladder")


# ---------------------------------------------------------------------------
def fig_decomposition():
    fig, ax = plt.subplots(figsize=(4.6, 2.1))
    style(ax)

    rows = [("top 10", 285, 51, 164), ("top 2", 378, 86, 36)]
    y = np.arange(len(rows))[::-1]

    for (name, all_, none, rest), yy in zip(rows, y):
        ax.barh(yy, all_, color=ACCENT, height=0.45)
        ax.barh(yy, none, left=all_, color=AMBER, height=0.45)
        ax.barh(yy, rest, left=all_ + none, color=ACCENTDIM, height=0.45)
        ax.text(all_ / 2, yy, str(all_), ha="center", va="center",
                fontsize=7.2, color=BG, weight="bold")
        ax.text(all_ + none / 2, yy, str(none), ha="center", va="center",
                fontsize=7.2, color=BG, weight="bold")
        ax.text(all_ + none + rest / 2, yy, str(rest), ha="center",
                va="center", fontsize=7.2, color=TXT, weight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in rows])
    ax.set_xlim(0, 500)
    ax.set_xlabel("instances of 500")
    ax.set_title("Where the five hundred instances go")
    ax.legend(handles=[
        plt.Rectangle((0, 0), 1, 1, color=ACCENT),
        plt.Rectangle((0, 0), 1, 1, color=AMBER),
        plt.Rectangle((0, 0), 1, 1, color=ACCENTDIM)],
        labels=["solved by all", "solved by none", "discriminating"],
        loc="lower center", bbox_to_anchor=(0.5, -0.42), ncol=3, fontsize=6.8)
    save(fig, "fig_decomposition")


# ---------------------------------------------------------------------------
def fig_nesting():
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    style(ax)

    bands = ["frontier\n(16)", "strong\n(38)", "mid\n(48)", "weak\n(23)"]
    observed = [0.935, 0.913, 0.828, 0.712]
    baseline = [0.774, 0.708, 0.530, 0.370]

    x = np.arange(len(bands))
    w = 0.38
    ax.bar(x - w / 2, observed, w, color=ACCENT, label="observed nesting")
    ax.bar(x + w / 2, baseline, w, color=ACCENTDIM,
           label="score-implied baseline")
    for i in range(len(bands)):
        ax.text(x[i] - w / 2, observed[i] + 0.015, "%.3f" % observed[i],
                ha="center", va="bottom", fontsize=6.4, color=ACCENT)
        ax.text(x[i], 0.03, "excess +%.3f" % (observed[i] - baseline[i]),
                ha="center", va="bottom", fontsize=6.4, color=AMBER,
                bbox=dict(facecolor=BG, edgecolor="none", pad=1.0, alpha=0.9))

    ax.set_xticks(x)
    ax.set_xticklabels(bands)
    ax.set_ylim(0, 1.22)
    ax.set_ylabel("coverage coefficient")
    ax.set_xlabel("ability band (resolved instances)")
    ax.set_title("Nested, not complementary")
    # the legend sits inside the axes, in the clear band above the
    # tallest bar label, so that it clears both the excess annotations
    # at the foot of each pair and the figure title above the axes
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.995), ncol=2,
              fontsize=6.8, columnspacing=1.8, handlelength=1.5,
              frameon=True, facecolor=BG, edgecolor="none", framealpha=0.92)
    save(fig, "fig_nesting")


# ---------------------------------------------------------------------------
def fig_discordance():
    fig, ax = plt.subplots(figsize=(4.6, 2.3))
    style(ax)

    labels = ["median gap\nbetween adjacent\nranks", "median\ndiscordance",
              "instances needed\nper system"]
    values = [1, 61, 734000]
    colours = [AMBER, ACCENT, ACCENTDIM]
    y = np.arange(len(labels))[::-1]
    ax.barh(y, values, color=colours, height=0.5)
    ax.set_xscale("log")
    ax.set_xlim(0.5, 3e6)
    for yy, v in zip(y, values):
        ax.text(v * 1.25, yy, "{:,}".format(v), va="center", fontsize=7.6,
                color=TXT, weight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=6.8)
    ax.set_xlabel("instances (logarithmic)")
    ax.set_title("One instance of difference, sixty-one of disagreement")
    save(fig, "fig_discordance")


# ---------------------------------------------------------------------------
def fig_ranges():
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    style(ax)

    labels = ["within-model\nscaffold range\n(median)",
              "within-scaffold\nmodel range\n(median)",
              "replication floor\n(same pair, later date)",
              "spread of the\ntop thirty"]
    values = [15.6, 12.0, 5.4, 8.8]
    colours = [AMBER, ACCENT, ACCENTDIM, TXTDIM]

    y = np.arange(len(labels))[::-1]
    ax.barh(y, values, color=colours, height=0.5)
    for yy, v in zip(y, values):
        ax.text(v + 0.4, yy, "%.1f pp" % v, va="center", fontsize=7.4,
                color=TXT, weight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=6.8)
    ax.set_xlim(0, 34)
    ax.set_xlabel("percentage points")
    ax.set_title("What moves a score on this leaderboard")
    save(fig, "fig_ranges")


# ---------------------------------------------------------------------------
def fig_funnel():
    fig, ax = plt.subplots(figsize=(4.6, 2.4))
    style(ax)

    # The axis carries the stage names only. The parenthetical rates
    # (31.7 per cent kept, o3 failing on 64 runs, 59.4 per cent
    # materially defective) are set in the paragraph immediately above
    # the figure, where they can be read at full size; at 6.2 pt on a
    # five-column axis they collide with their neighbours.
    stages = ["annotated",
              "passed the\nfilter",
              "sampled into\nVerified",
              "audited\nin 2026",
              "materially\ndefective"]
    values = [1699, 539, 500, 138, 82]
    colours = [ACCENTDIM, ACCENTDIM, ACCENT, AMBER, AMBER]

    x = np.arange(len(stages))
    ax.bar(x, values, color=colours, width=0.6)
    for i, v in enumerate(values):
        ax.text(i, v + 40, "{:,}".format(v), ha="center", va="bottom",
                fontsize=7.2, color=TXT, weight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(stages, fontsize=6.6)
    ax.set_xlim(-0.62, len(stages) - 0.38)
    ax.set_ylim(0, 1950)
    ax.set_ylabel("samples")
    ax.set_title("From the curation to the audit")
    save(fig, "fig_funnel")


# ---------------------------------------------------------------------------
def fig_contamination():
    fig, ax = plt.subplots(figsize=(4.6, 2.4))
    style(ax)

    models = ["ERNIE-5.5\n-Flash-Base", "MiMo-V2.5\n-Base",
              "DeepSeek-V4\n-Flash-Base", "Hy3-preview\n-Base"]
    cost = [16.6, 5.0, 1.5, 1.3]
    humaneval = [96, 0, 9, None]
    openbook = [85, 0, 0, None]

    x = np.arange(len(models))
    ax.bar(x, cost, color=AMBER, width=0.52)
    for i, v in enumerate(cost):
        ax.text(i, v + 0.5, "%.1f" % v, ha="center", va="bottom",
                fontsize=7.2, color=TXT, weight="bold")
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=6.4)
    ax.set_ylim(0, 20)
    ax.set_ylabel("points lost to the Anti-Hack score")
    ax.set_title("What the leaked examples are worth")

    ax2 = ax.twinx()
    ax2.spines["top"].set_visible(False)
    ax2.plot(x[:3], humaneval[:3], "o", ms=5, color=ACCENT,
             label="HumanEval problems leaked")
    ax2.plot(x[:3], openbook[:3], "s", ms=4.4, color=ACCENTDIM,
             label="OpenBookQA questions leaked")
    ax2.set_ylim(-4, 108)
    ax2.set_ylabel("per cent of the benchmark leaked", color=TXTDIM)
    ax2.tick_params(colors=TXTDIM)
    ax2.legend(loc="upper right", fontsize=6.6)
    save(fig, "fig_contamination")


# ---------------------------------------------------------------------------
def fig_budget():
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    style(ax)

    # the two-proportion sample size, which reproduces the published
    # 734,000 at a gap of one instance in five hundred
    z_a, z_b = 1.959964, 0.841621
    p1 = 0.75
    gaps = np.array([1, 2, 3, 5, 10, 20], dtype=float) * 0.2   # per cent
    n = []
    for d in gaps:
        p2 = p1 + d / 100.0
        pb = (p1 + p2) / 2.0
        v = (z_a * math.sqrt(2 * pb * (1 - pb))
             + z_b * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (d / 100.0) ** 2
        n.append(v)

    ax.plot(gaps, n, "-o", color=ACCENT, lw=1.6, ms=5)
    ax.axhline(500, color=AMBER, lw=1.2, ls=(0, (5, 3)))
    ax.text(20.4, 520, "SWE-bench Verified: 500", ha="right", va="bottom",
            fontsize=6.8, color=AMBER)
    ax.axvline(0.2, color=TXTDIM, lw=0.8, ls=(0, (2, 3)))
    ax.plot([0.2], [734000], "o", ms=6, color=ACCENT, mec=BG, mew=1.0,
            zorder=6)
    ax.annotate("one instance\n734,000 needed", xy=(0.2, 734000),
                xytext=(2.6, 2.6e5), fontsize=6.8, color=TXT,
                arrowprops=dict(arrowstyle="->", color=TXTDIM, lw=0.8))

    ax.set_yscale("log")
    ax.set_xscale("log")
    ax.set_xlim(0.15, 26)
    ax.set_ylim(200, 4e7)
    ax.set_xticks(gaps)
    ax.set_xticklabels(["%g" % g for g in gaps])
    ax.set_xlabel("detectable gap, percentage points")
    ax.set_ylabel("instances needed per system")
    ax.set_title("The resolution budget")
    save(fig, "fig_budget")


# ---------------------------------------------------------------------------
def fig_splits():
    fig, ax = plt.subplots(figsize=(4.6, 2.5))
    style(ax)

    names = ["Verified", "Lite", "Multimodal", "Test"]
    neff = [0.33, 0.54, 0.44, 0.52]
    sep = [0, 0, 0, 14]
    pairs = [29, 29, 11, 23]
    n = [500, 299, 301, 2294]

    size = [40 + 160 * np.log10(p) for p in pairs]
    colours = [AMBER if s == 0 else ACCENT for s in sep]
    ax.scatter(neff, sep, s=size, color=colours, alpha=0.85,
               edgecolor=BG, linewidth=0.8, zorder=5)
    for i, nm in enumerate(names):
        ax.annotate("%s\n$n=%s$, %d pairs" % (nm, "{:,}".format(n[i]),
                                               pairs[i]),
                    (neff[i], sep[i]), textcoords="offset points",
                    xytext=(11, -4), fontsize=6.6, color=TXT)

    ax.set_xlim(0.28, 0.72)
    ax.set_ylim(-2, 17)
    ax.set_xlabel("$n_{\\mathrm{eff}} / n$ at the top ten")
    ax.set_ylabel("adjacent pairs separable")
    ax.set_title("Irresolvability tracks convergence, not the benchmark")
    save(fig, "fig_splits")


if __name__ == "__main__":
    fig_ladder()
    fig_decomposition()
    fig_nesting()
    fig_discordance()
    fig_ranges()
    fig_funnel()
    fig_contamination()
    fig_budget()
    fig_splits()
