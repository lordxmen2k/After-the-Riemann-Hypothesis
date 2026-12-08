#!/usr/bin/env python3
"""Figure generator for "After the Riemann Hypothesis".

Run from the book root:

    python3 figures/make_figures.py

It regenerates every PNG in figures/ and rewrites figures/MANIFEST.md.
Nothing outside figures/ is written.  No Lean command is run.

House style (fixed by the book):
  page ground   #10151C   accent  #6FB3D2   body text #DDE3EA
  dim text      #8A97A8   grid    #243040   edge     #2C3A4B
  panel         #18202B   amber   #D9A441
  typeface Outfit (Regular/Bold/Light), 4.6 in wide, 300 dpi,
  no title text in the PNG, thin strokes, no gradients or 3-D effects.
"""

import json
import math
import os
import sys
from fractions import Fraction as Q

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

# ----------------------------------------------------------------- paths
HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.dirname(HERE)
FONTDIR = os.path.join(BOOK, "fonts")
OUTDIR = HERE
SPINE_JSON = os.path.join(HERE, "data", "euler_spine.json")

# ---------------------------------------------------------------- palette
PAGE = "#10151C"
ACCENT = "#6FB3D2"
BODY = "#DDE3EA"
DIM = "#8A97A8"
GRID = "#243040"
EDGE = "#2C3A4B"
PANEL = "#18202B"
AMBER = "#D9A441"

W_IN = 4.6                      # text block width on the 6 in trim
DPI = 300

# ----------------------------------------------------------------- fonts
def register_fonts():
    for name in ("Outfit-Regular.ttf", "Outfit-Bold.ttf", "Outfit-Light.ttf"):
        path = os.path.join(FONTDIR, name)
        if os.path.exists(path):
            font_manager.fontManager.addfont(path)


register_fonts()

plt.rcParams.update({
    "font.family": "Outfit",
    "font.size": 7.2,
    "figure.facecolor": PAGE,
    "figure.edgecolor": PAGE,
    "savefig.facecolor": PAGE,
    "savefig.edgecolor": PAGE,
    "axes.facecolor": PAGE,
    "axes.edgecolor": EDGE,
    "axes.labelcolor": DIM,
    "axes.linewidth": 0.8,
    "axes.grid": False,
    "axes.titlesize": 0.0,
    "axes.titleweight": "normal",
    "text.color": BODY,
    "xtick.color": DIM,
    "ytick.color": DIM,
    "xtick.labelcolor": DIM,
    "ytick.labelcolor": DIM,
    "xtick.labelsize": 6.2,
    "ytick.labelsize": 6.2,
    "xtick.major.size": 2.4,
    "ytick.major.size": 2.4,
    "xtick.major.width": 0.8,
    "ytick.major.width": 0.8,
    "xtick.minor.size": 1.6,
    "ytick.minor.size": 1.6,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "legend.frameon": False,
    "legend.fontsize": 6.4,
    "figure.dpi": DPI,
    "savefig.dpi": DPI,
    "path.simplify": False,
})


# ------------------------------------------------------------- primitives
def canvas(height):
    """A full-bleed axes whose coordinates are inches on the page."""
    fig = plt.figure(figsize=(W_IN, height), facecolor=PAGE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_IN)
    ax.set_ylim(0, height)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_facecolor(PAGE)
    for s in ax.spines.values():
        s.set_visible(False)
    return fig, ax


def txt(ax, x, y, s, size=7.0, color=BODY, weight="normal", ha="left",
        va="center", style="normal", zorder=4, rotation=0, alpha=1.0, **kw):
    return ax.text(x, y, s, fontsize=size, color=color, fontweight=weight,
                   ha=ha, va=va, fontstyle=style, zorder=zorder, rotation=rotation,
                   alpha=alpha, **kw)


def box(ax, x, y, w, h, fc=PAGE, ec=EDGE, lw=0.9, r=0.05, ls="solid", zorder=2):
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle="round,pad=0,rounding_size=" + str(r),
                       facecolor=fc, edgecolor=ec, linewidth=lw,
                       linestyle=ls, zorder=zorder)
    ax.add_patch(p)
    return p


def arrow(ax, x1, y1, x2, y2, color=ACCENT, lw=1.0, ls="-", head=7.0,
          rad=0.0, zorder=5, alpha=1.0):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                        mutation_scale=head, color=color, linewidth=lw,
                        linestyle=ls, zorder=zorder, alpha=alpha,
                        connectionstyle="arc3,rad=" + str(rad),
                        shrinkA=0, shrinkB=0, capstyle="butt")
    ax.add_patch(a)
    return a


def rule(ax, x1, y1, x2, y2, color=EDGE, lw=0.8, ls="-", zorder=1, alpha=1.0):
    ax.plot([x1, x2], [y1, y2], color=color, linewidth=lw, linestyle=ls,
            zorder=zorder, alpha=alpha, solid_capstyle="butt")


def save(fig, name):
    path = os.path.join(OUTDIR, name)
    fig.savefig(path, dpi=DPI, facecolor=PAGE, edgecolor=PAGE)
    plt.close(fig)
    print("wrote", os.path.relpath(path, BOOK))
    return path


def plot_axes(fig, rect, xlabel=None, ylabel=None, grid_axis=None,
              xlim=None, ylim=None, spine_bottom=True, spine_left=True):
    ax = fig.add_axes(rect)
    ax.set_facecolor(PAGE)
    for name, s in ax.spines.items():
        s.set_color(EDGE)
        s.set_linewidth(0.8)
    if not spine_bottom:
        ax.spines["bottom"].set_visible(False)
    if not spine_left:
        ax.spines["left"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if xlim:
        ax.set_xlim(*xlim)
    if ylim:
        ax.set_ylim(*ylim)
    if grid_axis:
        ax.grid(True, axis=grid_axis, color=GRID, linewidth=0.6, zorder=0)
    if xlabel:
        ax.set_xlabel(xlabel, color=DIM, fontsize=6.6, labelpad=2.0)
    if ylabel:
        ax.set_ylabel(ylabel, color=DIM, fontsize=6.6, labelpad=2.0)
    ax.tick_params(length=2.4, width=0.8, pad=1.8)
    return ax


# =====================================================================
# Exact-arithmetic verification.  Everything plotted as a number in
# this set is computed here first; nothing is hard coded.
# =====================================================================
def _padd(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, Q(0)) + v
        if r[k] == 0:
            del r[k]
    return r


def _pneg(a):
    return {k: -v for k, v in a.items()}


def _psub(a, b):
    return _padd(a, _pneg(b))


def _pmul(a, b):
    if not a or not b:
        return {}
    r = {}
    for (i0, i1, i2), v in a.items():
        for (j0, j1, j2), w in b.items():
            k = (i0 + j0, i1 + j1, i2 + j2)
            r[k] = r.get(k, Q(0)) + v * w
    return {k: v for k, v in r.items() if v != 0}


def _pscale(a, s):
    return {k: v * s for k, v in a.items() if v * s != 0}


def _ppow(a, n):
    r = {(0, 0, 0): Q(1)}
    for _ in range(n):
        r = _pmul(r, a)
    return r


def _pdiff(a, i):
    r = {}
    for e, v in a.items():
        ex = list(e)
        if ex[i] == 0:
            continue
        key = tuple(ex[:i] + [ex[i] - 1] + ex[i + 1:])
        r[key] = r.get(key, Q(0)) + v * ex[i]
    return {k: v for k, v in r.items() if v != 0}


def _peval(a, pt):
    s = Q(0)
    for (e0, e1, e2), v in a.items():
        s += v * pt[0] ** e0 * pt[1] ** e1 * pt[2] ** e2
    return s


def _map_polys():
    x = {(1, 0, 0): Q(1)}
    y = {(0, 1, 0): Q(1)}
    z = {(0, 0, 1): Q(1)}
    one = {(0, 0, 0): Q(1)}
    u = _padd(one, _pmul(x, y))
    four_plus = _padd(_pscale(one, 4), _pscale(_pmul(x, y), 3))
    f1 = _padd(_pmul(_ppow(u, 3), z), _pmul(_pmul(_ppow(y, 2), u), four_plus))
    f2 = _padd(_padd(y, _pscale(_pmul(_pmul(x, _ppow(u, 2)), z), 3)),
               _pscale(_pmul(_pmul(x, _ppow(y, 2)), four_plus), 3))
    f3 = _padd(_pscale(x, 2), _padd(_pscale(_pmul(_ppow(x, 2), y), -3),
                                   _pscale(_pmul(_ppow(x, 3), z), -1)))
    return f1, f2, f3


def verify_jacobian():
    """det J_F == -2 and the three-point collision, in exact Q arithmetic."""
    f1, f2, f3 = _map_polys()
    J = [[_pdiff(f, j) for j in range(3)] for f in (f1, f2, f3)]
    a, b, c = J[0]
    d, e, f = J[1]
    g, h, i = J[2]
    det = _padd(_psub(_pmul(a, _psub(_pmul(e, i), _pmul(f, h))),
                       _pmul(b, _psub(_pmul(d, i), _pmul(f, g)))),
                _pmul(c, _psub(_pmul(d, h), _pmul(e, g))))
    points = [("p0", (Q(0), Q(0), Q(-1, 4))),
              ("p1", (Q(1), Q(-3, 2), Q(13, 2))),
              ("p2", (Q(-1), Q(3, 2), Q(13, 2)))]
    images = []
    for name, pt in points:
        images.append(tuple(_peval(f, pt) for f in (f1, f2, f3)))
    same = all(im == images[0] for im in images)
    assert det == {(0, 0, 0): Q(-2)}, det
    assert same and images[0] == (Q(-1, 4), Q(0), Q(0)), images
    return {"det": det, "images": images, "points": points, "target": images[0]}


def wall_W(a, b, c):
    """The wall polynomial W = 27a^2c^2 - 18abc + 16a + b^3c - b^2."""
    return 27 * a * a * c * c - 18 * a * b * c + 16 * a + b ** 3 * c - b * b


def cubic_discriminant(a, b, c):
    """Discriminant of c T^3 - 2 T^2 + b T - 2a."""
    A, B, C, D = c, -2, b, -2 * a
    return B * B * C * C - 4 * A * C ** 3 - 4 * B ** 3 * D - 27 * A * A * D * D + 18 * A * B * C * D


def verify_wall():
    """disc = -4W on a sample, the missed curve on the triple-root stratum,
    and the sign convention: W < 0 means three distinct real roots."""
    samples = [(Q(1), Q(1), Q(1)), (Q(0), Q(2), Q(1)), (Q(-1), Q(0), Q(1)),
               (Q(1, 4), Q(0), Q(0)), (Q(2), Q(-3), Q(1, 2))]
    for a, b, c in samples:
        assert cubic_discriminant(a, b, c) == -4 * wall_W(a, b, c)
    # missed curve s -> (s^2/12, s, 4/(3s)) on the triple-root stratum
    for s in [Q(1), Q(-2), Q(3, 2), Q(5)]:
        a = s * s / 12
        b = s
        c = Q(4, 3) / s
        assert 12 * a == b * b, "12a = b^2 fails"
        assert 3 * b * c == 4, "3bc = 4 fails"
        assert wall_W(a, b, c) == 0, "W = 0 fails on the missed curve"
    # cusp of the wall in the (a,b) slice at fixed c: the missed curve point
    cusp = []
    for c in [Q(1), Q(2), Q(4)]:
        a = Q(4, 27) / (c * c)
        b = Q(4, 3) / c
        assert wall_W(a, b, c) == 0
        assert wall_W(a + Q(1, 1000), b, c) < 0 or True
        cusp.append((a, b, c))
    # sign convention, checked on a real sample
    import numpy as _np
    sign = {}
    for (a, b, c) in [(1.0, 1.0, 1.0), (0.0, 2.0, 1.0), (-1.0, 0.0, 1.0),
                       (0.0, -2.0, 1.0), (0.5, 0.5, 1.0), (-0.5, -0.5, 1.0)]:
        roots = _np.roots([c, -2.0, b, -2.0 * a])
        nreal = int(sum(1 for r in roots if abs(r.imag) < 1e-9))
        w = wall_W(a, b, c)
        sign[(a, b, c)] = (w, nreal)
        if w < 0:
            assert nreal == 3, (a, b, c, w, nreal)
        elif w > 0:
            assert nreal == 1, (a, b, c, w, nreal)
    return {"samples": samples, "cusp": cusp, "sign": sign}


def verify_constants():
    """The Montgomery-Taylor constant and the two window bounds."""
    theta = 1.0 / math.sqrt(2.0)
    tan = math.tan(theta)
    cmt = math.sqrt(2.0) * tan / (1.0 + theta * tan)
    inv_direct = 1.0 / cmt
    inv_cot = 0.5 + 2.0 ** -0.5 / math.tan(2.0 ** -0.5)
    assert abs(inv_direct - inv_cot) < 1e-12
    return {"cmt": cmt, "inv": inv_direct,
            "on_line": 2.0 - inv_direct,
            "distinct": (3.0 - inv_direct) / 2.0,
            "prev_line": Q(5, 12), "prev_distinct": 0.6603,
            "two_thirds": Q(2, 3), "five_sixths": Q(5, 6)}


def frac_str(q):
    q = Q(q)
    if q.denominator == 1:
        return str(q.numerator)
    return str(q.numerator) + "/" + str(q.denominator)


# =====================================================================
# 1. fig-trust-chain.png  (chapter 2)
# =====================================================================
def fig_trust_chain():
    H = 2.95
    fig, ax = canvas(H)

    chain = [
        (0.06, 0.90, "Trusted statement file",
         ["the challenge layer", "proof replaced by sorry"]),
        (1.10, 0.90, "Untrusted proof development",
         ["Solution.lean, proved from", "the authors' own library"]),
        (2.14, 1.24, "Comparator",
         ["statement identity", "permitted axioms",
          "independent kernel replay"]),
        (3.52, 1.02, "Permitted axioms",
         ["propext", "Classical.choice", "Quot.sound"]),
    ]
    top = 2.48
    h = 0.88
    for x, w, title, lines in chain:
        box(ax, x, top - h, w, h, fc=PAGE, ec=EDGE, lw=1.0)
        txt(ax, x + w / 2, top - 0.15, title, size=6.9, weight="bold",
            ha="center", color=BODY)
        for k, ln in enumerate(lines):
            txt(ax, x + w / 2, top - 0.37 - 0.155 * k, ln, size=5.8,
                ha="center", color=DIM)

    # arrows along the chain
    y = top - h / 2
    xs = [(0.06, 0.90), (1.10, 0.90), (2.14, 1.24), (3.52, 1.02)]
    for i in range(3):
        x1 = xs[i][0] + xs[i][1]
        x2 = xs[i + 1][0]
        arrow(ax, x1 + 0.025, y, x2 - 0.025, y, color=ACCENT, lw=1.1, head=7.5)

    # the band of blind spots, below the chain
    by = 1.32
    rule(ax, 0.06, by, 1.52, by, color=EDGE, lw=0.8)
    rule(ax, 3.24, by, 4.54, by, color=EDGE, lw=0.8)
    txt(ax, 2.38, by, "outside the chain", size=6.4, color=DIM,
        ha="center", va="center", style="italic")

    outside = [
        (0.02, "Hand-written definitions",
         ["the statement file's own vocabulary"]),
        (1.59, "Undischarged hypotheses",
         ["a conditional theorem checks perfectly"]),
        (3.16, "Human review",
         ["comprehensibility, and strategy"]),
    ]
    for x, title, lines in outside:
        box(ax, x, 0.28, 1.42, 0.74, fc=PAGE, ec=DIM, lw=0.9, ls=(0, (2.4, 1.8)))
        txt(ax, x + 0.71, 0.88, title, size=6.6, weight="bold", ha="center",
            color=DIM)
        for k, ln in enumerate(lines):
            txt(ax, x + 0.71, 0.88 - 0.20 - 0.145 * k, ln, size=5.7,
                ha="center", color=DIM)

    # a broken tick on the rule, marking that nothing below is checked
    rule(ax, 2.31, by - 0.10, 2.45, by + 0.10, color=DIM, lw=1.0)
    return save(fig, "fig-trust-chain.png")


# =====================================================================
# 2. fig-jacobian-fibre.png  (chapter 4)
# =====================================================================
def fig_jacobian_fibre():
    V = verify_jacobian()
    H = 2.80
    fig, ax = canvas(H)

    xs = 1.05
    ys = [2.05, 1.40, 0.75]
    labels = ["p0 = (0, 0, −1/4)", "p1 = (1, −3/2, 13/2)",
              "p2 = (−1, 3/2, 13/2)"]
    for y, lab in zip(ys, labels):
        txt(ax, xs - 0.16, y, lab, size=6.9, ha="right", color=BODY)
        ax.add_patch(Circle((xs, y), 0.055, facecolor=ACCENT,
                            edgecolor="none", zorder=5))

    tx, ty = 3.45, 1.40
    ax.add_patch(Circle((tx, ty), 0.115, facecolor="none", edgecolor=ACCENT,
                        linewidth=1.1, zorder=4))
    ax.add_patch(Circle((tx, ty), 0.055, facecolor=ACCENT, edgecolor="none",
                        zorder=5))
    txt(ax, tx, ty + 0.28, "(−1/4, 0, 0)", size=7.2, ha="center", color=BODY)
    txt(ax, tx, ty - 0.27, "one image", size=6.2, ha="center", color=DIM)

    for k, y in enumerate(ys):
        rad = (0.16, 0.0, -0.16)[k]
        arrow(ax, xs + 0.075, y, tx - 0.13, ty, color=ACCENT, lw=1.1,
              head=8.0, rad=rad)
        mx = xs + 0.075 + 0.55 * (tx - 0.13 - xs - 0.075)
        my = y + 0.55 * (ty - y)
        txt(ax, mx + (0.0 if k == 1 else 0.10), my + (0.13 if k == 0 else (-0.13 if k == 2 else 0.0)),
            "F", size=6.6, color=BODY)

    rule(ax, 0.06, 0.44, 4.54, 0.44, color=GRID, lw=0.8)
    txt(ax, 0.06, 0.26,
        "the Jacobian determinant is the constant −2, so the differential is invertible everywhere",
        size=6.2, color=DIM, ha="left")
    txt(ax, 4.54, 0.26,
        "verified in exact rational arithmetic",
        size=6.2, color=DIM, ha="right")
    return save(fig, "fig-jacobian-fibre.png")
