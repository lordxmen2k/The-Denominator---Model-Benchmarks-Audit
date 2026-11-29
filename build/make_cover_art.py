#!/usr/bin/env python3
"""
Cover plates for "The Quantum Ledger".

Cover style, drawn at random from the house pool and recorded in
research/cover_draw.json: WOODCUT / LINOCUT.

The subject of the book is a number with a denominator attached, so the two
plates are the two halves of a ledger. The front plate is the numerator --
the logical error rate falling as the code distance grows, on the
Quantinuum paper's own fitted law. The back plate is the denominator --
the physical-qubit cost of that distance, which is the part nobody prints.

The linocut idiom is carried by the paper ground (warm cream, with grain
and fibres), by the ink (near-black, with a vermilion second colour), by
the hatched shading under the curve, and by a final pass that displaces
the whole plate by a smooth random field so that no edge is mechanically
straight. Every line is drawn as though cut.

Every number on these plates comes from arXiv:2610.24077 (Lavasani et al.,
Quantinuum, 16 October 2026):

  * triangular colour code, distances 3, 5 and 7;
  * 13, 37 and 73 physical qubits per logical qubit, which is exactly
    (3d^2 - 1)/2 -- the [[(3d^2+1)/4, 1, d]] data qubits plus as many
    again in SWAP-superdense syndrome ancillas;
  * logical error per syndrome-extraction round, Tesseract decoder:
    5.5e-4 (d=3), 3.8e-5 (d=5), 5.0e-6 (d=7), normalised as
    (n_F/n)/(r + 1/2) with r = 20;
  * the suppression factor Lambda = 12 (+3/-2), from the paper's fit of
    log(LER(d)) = -(log(Lambda)/2) d + c.

The front plate therefore plots the *measured* points where the paper put
them and draws the *fitted* law through the extrapolation, which is the
distinction the book is about. The two are not the same thing and the
picture does not pretend they are.

Both plates are 6 x 9 in at 300 DPI (1800 x 2700 px), written as PNG.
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
W, H = 6 * DPI, 9 * DPI

# --- the linocut palette ---------------------------------------------------
PAPER = "#EFE6D3"
INK = "#171310"
VERM = "#B23A26"
INKDIM = "#6E6459"

# --- the record, from arXiv:2610.24077 ------------------------------------
# Logical error per syndrome-extraction round, Tesseract decoder.
LER = {3: 5.5e-4, 5: 3.8e-5, 7: 5.0e-6}
# The paper's fitted suppression factor per two in code distance.
LAMBDA = 12.0
# Physical qubits per logical qubit: (3d^2 - 1)/2 exactly.
QUBITS = {3: 13, 5: 37, 7: 73}

# The error budget: one failure per 10^21 operations, roughly what a
# billion-gate algorithm tolerates.
TARGET = 1e-21

# The distance the fitted law demands for that budget, rounded up to the
# next admissible odd distance (the triangular colour code exists only at
# odd distances).
D_CROSS = 7 + 2 * math.log((LER[7] / TARGET), LAMBDA)
D_NEED = int(math.ceil(D_CROSS / 2.0)) * 2 - 1

RNG = np.random.default_rng(20261130)


def physical_qubits(d):
    """Physical qubits per logical qubit for the triangular colour code."""
    return (3.0 * d * d - 1.0) / 2.0


def fitted_ler(d):
    """The paper's fitted law, log(LER(d)) = -(log(Lambda)/2) d + c."""
    return LER[7] * LAMBDA ** ((7.0 - d) / 2.0)


# ---------------------------------------------------------------------------
# The carved look
# ---------------------------------------------------------------------------

def rough_line(ax, x0, y0, x1, y1, color=INK, lw=1.0, n=60, jitter=0.012,
               seed=0):
    """A line drawn as a run of short, slightly displaced cuts."""
    r = np.random.default_rng(seed)
    xs = np.linspace(x0, x1, n)
    ys = np.linspace(y0, y1, n)
    jx = r.normal(0, jitter, n)
    jy = r.normal(0, jitter, n)
    ax.plot(xs + jx, ys + jy, color=color, lw=lw, solid_capstyle="round",
            zorder=3)


def hatch(ax, xs, ys, color=INK, spacing=0.055, lw=0.7, slope=0.8,
          seed=0, opacity=1.0):
    """Fill a region under a curve with engraved hatch lines."""
    r = np.random.default_rng(seed)
    xs = np.asarray(xs)
    ys = np.asarray(ys)
    xmin, xmax = float(np.min(xs)), float(np.max(xs))
    ymin = float(np.min(ys))
    n = int((xmax - xmin) / spacing)
    for i in range(n + 1):
        xb = xmin + i * spacing + r.uniform(-0.012, 0.012)
        if xb < xs[0] or xb > xs[-1]:
            continue
        j = int(np.clip(np.searchsorted(xs, xb) - 1, 0, len(xs) - 2))
        t = (xb - xs[j]) / (xs[j + 1] - xs[j])
        ytop = ys[j] + t * (ys[j + 1] - ys[j])
        if ytop <= ymin:
            continue
        dx = slope * (ytop - ymin)
        ax.plot([xb, xb + dx], [ymin, ytop], color=color, lw=lw,
                alpha=opacity, solid_capstyle="butt", zorder=2)


def paper_texture(rgb):
    """Grain, fibres and a faint blotch, so the ground is not a flat fill."""
    h, w, _ = rgb.shape
    grain = RNG.normal(0.0, 2.6, (h, w))
    # low-frequency blotch, smoothed by bilinear upsampling so that it
    # reads as the uneven tone of a laid sheet rather than as blocks
    small = RNG.normal(0.0, 1.0, (26, 20))
    ys = np.linspace(0, small.shape[0] - 1, h)
    xs = np.linspace(0, small.shape[1] - 1, w)
    y0 = np.clip(np.floor(ys).astype(int), 0, small.shape[0] - 2)
    x0 = np.clip(np.floor(xs).astype(int), 0, small.shape[1] - 2)
    fy = (ys - y0)[:, None]
    fx = (xs - x0)[None, :]
    blotch = (small[y0][:, x0] * (1 - fy) * (1 - fx)
              + small[y0 + 1][:, x0] * fy * (1 - fx)
              + small[y0][:, x0 + 1] * (1 - fy) * fx
              + small[y0 + 1][:, x0 + 1] * fy * fx) * 2.2
    # a few long fibres
    fibre = np.zeros((h, w))
    for _ in range(70):
        y0 = RNG.integers(0, h)
        x0 = RNG.integers(0, w)
        ang = RNG.uniform(0, math.pi)
        length = RNG.integers(60, 420)
        for t in range(length):
            x = int(x0 + t * math.cos(ang)) % w
            y = int(y0 + t * math.sin(ang)) % h
            fibre[y, x] += RNG.uniform(-6, 6)
    noise = grain + blotch + fibre
    for c in range(3):
        rgb[:, :, c] = np.clip(rgb[:, :, c] + noise, 0, 255)
    return rgb


def carve(rgb, strength=2.2, bleed=0.30, seed=11):
    """Displace the plate by a smooth random field and let the ink bleed."""
    h, w, _ = rgb.shape
    r = np.random.default_rng(seed)
    # a smooth random field, built by summing a few low-frequency waves
    field = np.zeros((h, w))
    for _ in range(7):
        fx = RNG.uniform(0.6, 3.2) * math.pi
        fy = RNG.uniform(0.6, 3.2) * math.pi
        ph = RNG.uniform(0, 2 * math.pi)
        amp = 1.0 / (1.0 + 0.9 * math.hypot(fx, fy) / math.pi)
        field += amp * np.sin(fx * np.arange(w)[None, :] / w * 2 * math.pi
                              + fy * np.arange(h)[:, None] / h * 2 * math.pi
                              + ph)
    dy = np.clip(field / (np.abs(field).max() + 1e-9) * strength, -6, 6)
    dx = np.roll(dy, 37, axis=1) * 0.8

    yy = np.arange(h)[:, None] + dy
    xx = np.arange(w)[None, :] + dx
    yy = np.clip(yy, 0, h - 1.001)
    xx = np.clip(xx, 0, w - 1.001)
    y0 = np.floor(yy).astype(int)
    x0 = np.floor(xx).astype(int)
    fy = yy - y0
    fx = xx - x0
    y1 = np.minimum(y0 + 1, h - 1)
    x1 = np.minimum(x0 + 1, w - 1)

    out = (rgb[y0, x0] * (1 - fy)[..., None] * (1 - fx)[..., None]
           + rgb[y1, x0] * fy[..., None] * (1 - fx)[..., None]
           + rgb[y0, x1] * (1 - fy)[..., None] * fx[..., None]
           + rgb[y1, x1] * fy[..., None] * fx[..., None])
    # ink bleed: a soft darkening of the edges
    if bleed > 0:
        k = np.ones((3, 3)) / 9.0
        soft = np.zeros_like(out)
        for c in range(3):
            acc = out[:, :, c]
            for dy_ in (-1, 0, 1):
                for dx_ in (-1, 0, 1):
                    acc = acc + np.roll(np.roll(out[:, :, c], dy_, axis=0),
                                        dx_, axis=1)
            soft[:, :, c] = acc / 9.0
        out = out * (1 - bleed) + soft * bleed
    return np.clip(out, 0, 255).astype(np.uint8)


def finish(fig, name):
    """Save through the paper and carve passes."""
    import io
    from PIL import Image
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    img = np.array(Image.open(buf).convert("RGB"))
    img = paper_texture(img)
    img = carve(img)
    p = FIG / name
    Image.fromarray(img).save(p, dpi=(DPI, DPI))
    print("wrote", p)


# ---------------------------------------------------------------------------
# The plates
# ---------------------------------------------------------------------------

def legend(ax, x, y, items):
    """A small engraved key: a swatch and its label, stacked."""
    for i, (kind, label) in enumerate(items):
        yy = y - i * 0.27
        if kind == "line":
            ax.plot([x, x + 0.28], [yy, yy], color=INK, lw=3.2,
                    solid_capstyle="round", zorder=6)
        else:
            ax.plot([x + 0.14], [yy], marker="o", ms=8.0, color=PAPER,
                    mec=INK, mew=1.8, zorder=6)
        ax.text(x + 0.40, yy, label, ha="left", va="center", fontsize=7.8,
                color=INK)


def ground():
    """The sheet the plates are cut on."""
    fig = plt.figure(figsize=(6, 9), dpi=DPI, facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 9)
    ax.axis("off")
    return fig, ax


def front_plate():
    fig, ax = ground()

    x0, x1 = 1.20, 5.62
    y0, y1 = 3.05, 5.52
    dmin, dmax = 3.0, 60.0
    emin, emax = 1e-6, 1e-2

    def px(d):
        return x0 + (math.log10(d) - math.log10(dmin)) / \
            (math.log10(dmax) - math.log10(dmin)) * (x1 - x0)

    def py(e):
        return y1 + (math.log10(e) - math.log10(emax)) / \
            (math.log10(emin) - math.log10(emax)) * (y0 - y1)

    # the rules of the plate
    rough_line(ax, x0, y0, x1, y0, lw=1.8, seed=1)
    rough_line(ax, x0, y0, x0, y1, lw=1.8, seed=2)

    for k in range(2, 7):
        e = 10.0 ** (-k)
        rough_line(ax, x0, py(e), x1, py(e), color=INKDIM, lw=0.5, seed=10 + k)
        ax.text(x0 - 0.09, py(e), r"$10^{-%d}$" % k, ha="right", va="center",
                fontsize=8.0, color=INK)
    for d in (3, 5, 7, 15, 30, 60):
        ax.text(px(d), y0 - 0.12, str(d), ha="center", va="top",
                fontsize=7.2, color=INK)

    # the fitted law, drawn from the measured points out to the frame
    ds = np.linspace(3.0, 60.0, 500)
    inside = [d for d in ds if fitted_ler(d) >= emin]
    d_end = max(inside)
    dd = np.linspace(3.0, d_end, 200)
    xs = [px(d) for d in dd]
    ys = [py(fitted_ler(d)) for d in dd]

    hatch(ax, xs, ys, color=INK, spacing=0.052, lw=0.8, slope=0.8, seed=21,
          opacity=0.8)
    ax.plot(xs, ys, color=INK, lw=3.2, solid_capstyle="round", zorder=4)

    # the measured points
    for d in (3, 5, 7):
        ax.plot([px(d)], [py(LER[d])], marker="o", ms=9.0, color=PAPER,
                mec=INK, mew=2.0, zorder=6)

    legend(ax, 1.35, 5.30, [
        ("line", r"$\Lambda = 12$, fitted"),
        ("dot", "measured, d = 3, 5, 7"),
    ])

    # the vermilion line: where an algorithm's budget would need the code
    ax.plot([px(D_NEED), px(D_NEED)], [y0, y1], color=VERM, lw=1.6,
            ls=(0, (5, 4)), zorder=5)
    ax.text(px(D_NEED) - 0.12, y1 - 0.06, "d = %d" % D_NEED, ha="right",
            va="top", fontsize=8.8, color=VERM, weight="bold")

    # the gap, along the axis
    ax.annotate("", xy=(px(D_NEED), y0 + 0.13), xytext=(px(7), y0 + 0.13),
                arrowprops=dict(arrowstyle="<->", color=VERM, lw=1.3,
                                shrinkA=0, shrinkB=0), zorder=6)
    ax.text((px(7) + px(D_NEED)) / 2, y0 + 0.22, "5.3$\\times$ further",
            ha="center", va="bottom", fontsize=8.0, color=VERM)

    ax.text(x0, y1 + 0.09, "logical error per round", ha="left",
            va="bottom", fontsize=8.6, color=INK)
    ax.text((x0 + x1) / 2, y0 - 0.40, "code distance  d", ha="center",
            va="top", fontsize=8.6, color=INK)

    finish(fig, "cover_front_art.png")


def back_plate():
    fig, ax = ground()

    x0, x1 = 1.20, 5.62
    y0, y1 = 1.05, 3.45
    dmin, dmax = 3.0, 60.0
    cmin, cmax = 10.0, 8000.0

    def px(d):
        return x0 + (math.log10(d) - math.log10(dmin)) / \
            (math.log10(dmax) - math.log10(dmin)) * (x1 - x0)

    def py(c):
        return y1 + (math.log10(c) - math.log10(cmax)) / \
            (math.log10(cmin) - math.log10(cmax)) * (y0 - y1)

    rough_line(ax, x0, y0, x1, y0, lw=1.8, seed=3)
    rough_line(ax, x0, y0, x0, y1, lw=1.8, seed=4)

    ds = np.linspace(3.0, 60.0, 400)
    xs = [px(d) for d in ds]
    ys = [py(physical_qubits(d)) for d in ds]
    hatch(ax, xs, ys, color=INK, spacing=0.052, lw=0.8, slope=0.8, seed=31,
          opacity=0.8)
    ax.plot(xs, ys, color=INK, lw=3.2, solid_capstyle="round", zorder=4)

    for d in (3, 5, 7):
        ax.plot([px(d)], [py(QUBITS[d])], marker="o", ms=9.0, color=PAPER,
                mec=INK, mew=2.0, zorder=6)

    legend(ax, 1.35, 3.20, [
        ("line", r"(3d$^2-1$)/2"),
        ("dot", "measured, d = 3, 5, 7"),
    ])

    # the cost at the distance the budget demands
    ax.plot([px(D_NEED), px(D_NEED)], [y0, py(physical_qubits(D_NEED))],
            color=VERM, lw=1.6, ls=(0, (5, 4)), zorder=5)
    ax.plot([px(D_NEED)], [py(physical_qubits(D_NEED))], marker="o", ms=9.0,
            color=VERM, mec=PAPER, mew=2.0, zorder=6)
    ax.text(px(D_NEED) - 0.14, py(physical_qubits(D_NEED)) + 0.19,
            "2,053", ha="right", va="center", fontsize=10.5, color=VERM,
            weight="bold")
    ax.text(px(D_NEED) - 0.14, py(physical_qubits(D_NEED)) + 0.04,
            "physical qubits\nper logical qubit", ha="right", va="center",
            fontsize=7.6, color=VERM, linespacing=1.3)

    for c in (10, 100, 1000, 5000):
        rough_line(ax, x0, py(c), x1, py(c), color=INKDIM, lw=0.5, seed=40)
        ax.text(x0 - 0.09, py(c), "{:,}".format(c), ha="right", va="center",
                fontsize=8.0, color=INK)
    for d in (3, 5, 7, 15, 30, 60):
        ax.text(px(d), y0 - 0.12, str(d), ha="center", va="top",
                fontsize=7.2, color=INK)

    ax.text(x0, y1 + 0.09, "physical qubits per logical qubit", ha="left",
            va="bottom", fontsize=8.6, color=INK)
    ax.text((x0 + x1) / 2, y0 - 0.40, "code distance  d", ha="center",
            va="top", fontsize=8.6, color=INK)

    finish(fig, "cover_back_art.png")


if __name__ == "__main__":
    print("crossing distance:", round(D_CROSS, 2), "-> d =", D_NEED)
    print("physical qubits per logical there:", physical_qubits(D_NEED))
    front_plate()
    back_plate()
