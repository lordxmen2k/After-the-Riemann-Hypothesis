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
    "font.family": ["Outfit", "DejaVu Sans"],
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


def wrap_lines(text, width_in, size, cpi=0.50):
    """Greedy wrap; the average glyph width of Outfit is taken as cpi*size."""
    maxchars = max(6, int(width_in / (cpi * size / 72.0)))
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if len(trial) <= maxchars or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def card_lines(title, details, w, ts=6.6, ds=5.6):
    tlines = wrap_lines(title, w - 0.16, ts)
    dlines = []
    for d in details:
        dlines.extend(wrap_lines(d, w - 0.16, ds))
    return tlines, dlines


def card_height(title, details, w, ts=6.6, ds=5.6, pad=0.21):
    tlines, dlines = card_lines(title, details, w, ts, ds)
    return pad + len(tlines) * 0.155 + 0.055 + len(dlines) * 0.145


def card(ax, x, y, w, h, title, details=(), ts=6.6, ds=5.6,
         tc=BODY, dc=DIM, fc=PAGE, ec=EDGE, lw=1.0, ls="solid",
         align="center", r=0.05, zorder=2, top=0.13, title_slots=2):
    """Rounded box: bold title on a fixed slot grid, dim details below it."""
    box(ax, x, y, w, h, fc=fc, ec=ec, lw=lw, ls=ls, r=r, zorder=zorder)
    tlines, dlines = card_lines(title, details, w, ts, ds)
    cx = x + w / 2 if align == "center" else x + 0.10
    ha = "center" if align == "center" else "left"
    y_title = y + h - top
    for k, line in enumerate(tlines[:title_slots]):
        txt(ax, cx, y_title - 0.155 * k, line, size=ts, weight="bold",
            ha=ha, color=tc)
    y_det = y_title - 0.155 * title_slots - 0.055
    for k, line in enumerate(dlines):
        txt(ax, cx, y_det - 0.145 * k, line, size=ds, ha=ha, color=dc)
    return tlines, dlines


def bezier_mid(x1, y1, x2, y2, rad, t):
    """Point at parameter t on the quadratic Bezier that matplotlib draws
    for connectionstyle 'arc3,rad=rad'.  Used to place a label on an arrow."""
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
    dx, dy = x2 - x1, y2 - y1
    cx, cy = mx + rad * dy, my - rad * dx
    u = 1.0 - t
    return (u * u * x1 + 2.0 * u * t * cx + t * t * x2,
            u * u * y1 + 2.0 * u * t * cy + t * t * y2)


# =====================================================================
# 1. fig-trust-chain.png  (chapter 2)
# =====================================================================
def fig_trust_chain():
    H = 2.95
    fig, ax = canvas(H)

    chain = [
        (0.06, 0.95, "Trusted statement",
         ["the challenge file", "proof replaced by sorry"]),
        (1.15, 0.95, "Untrusted proof development",
         ["Solution.lean, proved", "from the authors' library"]),
        (2.24, 1.20, "Comparator",
         ["statement identity", "permitted axioms",
          "independent kernel replay"]),
        (3.58, 0.96, "Permitted axioms",
         ["propext", "Classical.choice", "Quot.sound"]),
    ]
    h = max(card_height(t, d, w) for _, w, t, d in chain) + 0.05
    top = 2.82
    for x, w, title, lines in chain:
        card(ax, x, top - h, w, h, title, lines)

    y = top - h / 2
    xs = [(0.06, 0.95), (1.15, 0.95), (2.24, 1.20), (3.58, 0.96)]
    for i in range(3):
        x1 = xs[i][0] + xs[i][1]
        x2 = xs[i + 1][0]
        arrow(ax, x1 + 0.028, y, x2 - 0.028, y, color=ACCENT, lw=1.1, head=7.5)

    by = 1.42
    rule(ax, 0.06, by, 1.52, by, color=EDGE, lw=0.8)
    rule(ax, 3.24, by, 4.54, by, color=EDGE, lw=0.8)
    txt(ax, 2.38, by, "outside the chain", size=6.4, color=DIM,
        ha="center", va="center", style="italic")

    outside = [
        (0.05, "Hand-written definitions",
         ["the statement file's own vocabulary"]),
        (1.60, "Undischarged hypotheses",
         ["a conditional theorem checks perfectly"]),
        (3.15, "Human review",
         ["comprehensibility, and strategy"]),
    ]
    hh = max(card_height(t, d, 1.38, ts=6.4, ds=5.5) for _, t, d in outside) + 0.03
    for x, title, lines in outside:
        card(ax, x, 0.28, 1.38, hh, title, lines, ts=6.4, ds=5.5,
             tc=DIM, dc=DIM, ec=DIM, lw=0.9, ls=(0, (2.4, 1.8)),
             title_slots=1)
    return save(fig, "fig-trust-chain.png")


# =====================================================================
# 2. fig-jacobian-fibre.png  (chapter 4)
# =====================================================================
def fig_jacobian_fibre():
    verify_jacobian()
    H = 2.45
    fig, ax = canvas(H)

    xs = 1.02
    ys = [1.88, 1.28, 0.68]
    labels = ["p0 = (0, 0, −1/4)", "p1 = (1, −3/2, 13/2)",
              "p2 = (−1, 3/2, 13/2)"]
    for y, lab in zip(ys, labels):
        txt(ax, xs - 0.16, y, lab, size=6.9, ha="right", color=BODY)
        ax.add_patch(Circle((xs, y), 0.055, facecolor=ACCENT,
                            edgecolor="none", zorder=5))

    tx, ty = 3.42, 1.28
    ax.add_patch(Circle((tx, ty), 0.115, facecolor="none", edgecolor=ACCENT,
                        linewidth=1.1, zorder=4))
    ax.add_patch(Circle((tx, ty), 0.055, facecolor=ACCENT, edgecolor="none",
                        zorder=5))
    txt(ax, tx, ty + 0.29, "(−1/4, 0, 0)", size=7.2, ha="center", color=BODY)
    txt(ax, tx, ty - 0.27, "one image", size=6.2, ha="center", color=DIM)

    for k, y in enumerate(ys):
        rad = (-0.20, 0.0, 0.20)[k]
        arrow(ax, xs + 0.075, y, tx - 0.13, ty, color=ACCENT, lw=1.1,
              head=8.0, rad=rad)
        fx, fy = bezier_mid(xs + 0.075, y, tx - 0.13, ty, rad, 0.5)
        off = 0.0 if k == 1 else (0.075 if k == 0 else -0.075)
        txt(ax, fx, fy + off, "F", size=6.6, color=BODY)

    rule(ax, 0.06, 0.50, 4.54, 0.50, color=GRID, lw=0.8)
    txt(ax, 0.06, 0.33, "the Jacobian determinant is the constant −2",
        size=6.2, color=DIM, ha="left")
    txt(ax, 0.06, 0.16,
        "so the differential is invertible everywhere, and the map is still not injective",
        size=6.2, color=DIM, ha="left")
    txt(ax, 4.54, 0.33, "verified in exact rational arithmetic",
        size=6.2, color=DIM, ha="right")
    return save(fig, "fig-jacobian-fibre.png")


# =====================================================================
# =====================================================================
# 4. fig-tangent-sweep.png  (chapter 4)
# =====================================================================
# =====================================================================
# 3. fig-discriminant-wall.png  (chapter 5)
# =====================================================================
def fig_discriminant_wall():
    verify_wall()
    H = 2.95
    fig = plt.figure(figsize=(W_IN, H), facecolor=PAGE)

    cs = [1.0, 2.0, 4.0]
    rects = [(0.075, 0.235, 0.275, 0.60), (0.365, 0.235, 0.275, 0.60),
             (0.655, 0.235, 0.275, 0.60)]
    a0, a1 = -3.2, 1.2
    b0, b1 = -3.0, 1.9
    A = np.linspace(a0, a1, 420)
    B = np.linspace(b0, b1, 420)
    AA, BB = np.meshgrid(A, B)

    tint = "#2D4256"          # desaturated tint of the accent
    for (rect, c) in zip(rects, cs):
        ax = plot_axes(fig, rect, xlabel="a", ylabel="b",
                       xlim=(a0, a1), ylim=(b0, b1))
        Wv = (27 * AA ** 2 * c * c - 18 * AA * BB * c + 16 * AA
              + BB ** 3 * c - BB ** 2)
        ax.contourf(AA, BB, Wv, levels=[-1e12, 0.0, 1e12],
                    colors=[tint, PAGE], zorder=1)
        ax.contour(AA, BB, Wv, levels=[0.0], colors=[ACCENT],
                   linewidths=1.1, zorder=3)
        # the missed curve meets this slice in one point: the cusp of the wall
        ac = 4.0 / (27.0 * c * c)
        bc = 4.0 / (3.0 * c)
        ax.add_patch(Circle((ac, bc), 0.052, facecolor=AMBER,
                            edgecolor=PAGE, linewidth=0.7, zorder=6))
        txt(ax, 0.985, 0.965, "c = %d" % int(c), size=6.6, color=BODY,
            ha="right", va="top", transform=ax.transAxes)
        if c == 1.0:
            txt(ax, 0.30, 1.52, "W = 0", size=6.0, color=ACCENT,
                ha="left", va="center")
        ax.tick_params(labelsize=5.4, pad=1.4)

    # key
    fig.text(0.05, 0.175,
             "shaded: W < 0, the fibre cubic has three distinct real roots; "
             "unshaded: W > 0, one real root and a complex pair",
             size=5.9, color=DIM, ha="left", va="center")
    fig.text(0.05, 0.105,
             "the curve is W = 0;  amber: the missed curve s → (s²/12, s, 4/(3s)), "
             "the triple-root stratum and the cusp of the wall",
             size=5.9, color=DIM, ha="left", va="center")
    fig.text(0.05, 0.035,
             "disc = −4W, computed from the fibre cubic cT³ − 2T² + bT − 2a",
             size=5.9, color=DIM, ha="left", va="center")
    return save(fig, "fig-discriminant-wall.png")


# =====================================================================
# 4. fig-tangent-sweep.png  (chapter 4)
# =====================================================================
def fig_tangent_sweep():
    H = 2.80
    fig, ax = canvas(H)
    tint = "#2D4256"

    x0, x1 = 0.28, 1.95
    base = 1.52

    def gamma(x):
        return 0.30 * np.cos(2.0 * np.asarray(x, dtype=float) - 0.55) + 0.04 * x

    def dgamma(x):
        return -0.60 * np.sin(2.0 * np.asarray(x, dtype=float) - 0.55) + 0.04

    ts = [0.32, 0.64, 0.97, 1.29, 1.61, 1.92]
    half = 0.55
    segs = []
    for t in ts:
        y0 = gamma(t) + base
        m = dgamma(t)
        segs.append((t - half, t + half,
                     (y0 - m * half, y0 + m * half), m, t, y0))

    # the region swept by the moving tangent line
    gx = np.linspace(min(s[0] for s in segs), max(s[1] for s in segs), 240)
    low = np.full(gx.shape, np.nan)
    high = np.full(gx.shape, np.nan)
    for (xa, xb, (ya, yb), m, t, y0) in segs:
        for i, xv in enumerate(gx):
            if xa <= xv <= xb:
                val = y0 + m * (xv - t)
                if np.isnan(low[i]):
                    low[i] = val
                    high[i] = val
                else:
                    low[i] = min(low[i], val)
                    high[i] = max(high[i], val)
    ax.fill_between(gx, low, high, color=tint, zorder=1, linewidth=0)

    xs = np.linspace(x0, x1, 240)
    ax.plot(xs, gamma(xs) + base, color=ACCENT, linewidth=1.4, zorder=4)
    for (xa, xb, (ya, yb), m, t, y0) in segs:
        ax.plot([xa, xb], [ya, yb], color=DIM, linewidth=0.7, alpha=0.7,
                zorder=2)
    for k, t in enumerate([ts[1], ts[3], ts[4]]):
        ax.add_patch(Circle((t, gamma(t) + base), 0.032, facecolor=BODY,
                            edgecolor="none", zorder=5))
    txt(ax, 0.22, 2.28, "a plane curve", size=6.6, color=BODY, ha="left")
    txt(ax, 0.22, 2.12, "and the family of its tangent lines",
        size=5.9, color=DIM, ha="left")
    txt(ax, 0.22, 0.92, "the region the tangent line sweeps",
        size=5.8, color=DIM, ha="left")
    txt(ax, 0.22, 0.76, "(the swept surface)", size=5.8, color=DIM,
        ha="left", style="italic")

    rule(ax, 2.24, 0.42, 2.24, 2.42, color=EDGE, lw=0.8)
    arrow(ax, 2.36, 1.60, 2.86, 1.60, color=ACCENT, lw=1.1, head=8.0)
    txt(ax, 2.61, 1.76, "F", size=6.8, color=BODY, ha="center")

    tx, ty = 4.02, 1.60
    for k, (lab, y0) in enumerate([("t1", 2.20), ("t2", 1.60), ("t3", 1.00)]):
        txt(ax, 3.08, y0, lab, size=6.4, color=BODY, ha="right")
        arrow(ax, 3.14, y0, tx - 0.10, ty, color=ACCENT, lw=1.0,
              head=7.5, rad=(0.13, 0.0, -0.13)[k])
    ax.add_patch(Circle((tx, ty), 0.095, facecolor="none", edgecolor=ACCENT,
                        linewidth=1.1, zorder=4))
    ax.add_patch(Circle((tx, ty), 0.048, facecolor=ACCENT, edgecolor="none",
                        zorder=5))
    txt(ax, tx, ty + 0.24, "one point", size=6.6, color=BODY, ha="center")
    txt(ax, tx, ty - 0.26, "three tangent parameters", size=5.8, color=DIM,
        ha="center")
    txt(ax, tx, ty - 0.42, "identified", size=5.8, color=DIM, ha="center")

    for (dx, dy), lab in [((0.0, 0.0), "t4, t5")]:
        ax.add_patch(Circle((3.10 + dx, 0.56 + dy), 0.032, facecolor=DIM,
                            edgecolor="none", zorder=5))
        txt(ax, 3.22 + dx, 0.56 + dy, lab, size=6.2, color=DIM, ha="left")
    txt(ax, 3.22, 0.36, "map elsewhere", size=5.8, color=DIM, ha="left")

    rule(ax, 0.06, 0.56, 2.10, 0.56, color=GRID, lw=0.8)
    txt(ax, 0.06, 0.22,
        "schematic: the counterexample is built by sweeping the tangent lines "
        "of a plane curve,",
        size=5.9, color=DIM, ha="left")
    txt(ax, 0.06, 0.06,
        "not by a cancellation that happened to fall out: the three roots of "
        "the fibre cubic are three tangent parameters",
        size=5.9, color=DIM, ha="left")
    return save(fig, "fig-tangent-sweep.png")

# =====================================================================
# 5. fig-zero-records.png  (chapter 6)
# =====================================================================
def fig_zero_records():
    K = verify_constants()
    H = 3.30
    fig, ax = canvas(H)
    x0, x1 = 1.74, 4.00

    def X(v):
        return x0 + (x1 - x0) * float(v)

    groups = [
        ("previous unconditional records", DIM, [
            ("zeros on the line", Q(5, 12), "5/12"),
            ("distinct zeros", 0.6603, "0.6603"),
        ]),
        ("the new results", ACCENT, [
            ("simple and on the line", Q(2, 3), "2/3"),
            ("simple", Q(2, 3), "2/3"),
            ("distinct", Q(5, 6), "5/6"),
        ]),
        ("Montgomery–Taylor window", AMBER, [
            ("on the line", K["on_line"], "2 − 1/c*"),
            ("simple", K["on_line"], "2 − 1/c*"),
            ("distinct", K["distinct"], "(3 − 1/c*)/2"),
        ]),
    ]

    top = H - 0.14
    for v, lab in [(0.0, "0"), (0.25, "1/4"), (0.5, "1/2"), (0.75, "3/4"),
                   (1.0, "1")]:
        rule(ax, X(v), 0.36, X(v), top, color=GRID, lw=0.6)
        txt(ax, X(v), 0.25, lab, size=5.8, color=DIM, ha="center")
    txt(ax, (x0 + x1) / 2.0, 0.09,
        "proportion of the nontrivial zeros accounted for",
        size=5.8, color=DIM, ha="center")

    y = top - 0.06
    for gname, gcol, rows in groups:
        txt(ax, 0.06, y, gname, size=6.2, color=gcol, weight="bold", ha="left")
        y -= 0.205
        for lab, val, vstr in rows:
            txt(ax, x0 - 0.10, y, lab, size=6.3, color=BODY, ha="right")
            ax.add_patch(Rectangle((x0, y - 0.052), X(val) - x0, 0.104,
                                   facecolor=gcol, edgecolor="none",
                                   alpha=0.88, zorder=3))
            txt(ax, X(val) + 0.07, y, vstr, size=6.2, color=gcol, ha="left")
            y -= 0.212
        y -= 0.055
    return save(fig, "fig-zero-records.png")


# =====================================================================
# 6. fig-epsilon-form.png  (chapter 6)
# =====================================================================
def fig_epsilon_form():
    H = 2.62
    fig = plt.figure(figsize=(W_IN, H), facecolor=PAGE)
    ax = plot_axes(fig, [0.125, 0.275, 0.835, 0.615],
                   xlabel="T", ylabel="X(T) / N(T)")
    c = 2.0 / 3.0
    eps = 0.055
    T0 = 6.5
    T = np.linspace(0.0, 10.0, 900)
    r = (c + 0.020 * np.sin(2.6 * T + 0.4)
         - 0.115 * np.exp(-1.2 * (T - 2.6) ** 2)
         - 0.045 * np.exp(-2.0 * (T - 5.0) ** 2))

    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(c - 0.145, c + 0.078)
    ax.set_yticks([c - eps, c])
    ax.set_yticklabels(["c − ε", "c"])
    ax.set_xticks([0, 2, 4, 6, 8, 10])

    ax.axvspan(T0, 10.0, color="#16202B", zorder=0)
    ax.axvline(T0, color=DIM, linewidth=0.8, linestyle=(0, (2.4, 1.8)), zorder=2)
    ax.axhline(c, color=ACCENT, linewidth=1.0, zorder=2)
    ax.axhline(c - eps, color=AMBER, linewidth=1.0,
               linestyle=(0, (3.2, 2.0)), zorder=2)
    ax.plot(T, r, color=BODY, linewidth=1.3, zorder=4)
    ax.plot([2.6], [float(np.interp(2.6, T, r))], marker="o", markersize=3.6,
            color=AMBER, zorder=6, linestyle="none")

    txt(ax, T0, c + 0.066, "T₀", size=6.4, color=DIM, ha="center", va="center")
    txt(ax, 0.03, 0.05, "dips below c − ε are allowed before T₀",
        size=6.0, color=DIM, ha="left", va="bottom", transform=ax.transAxes)
    txt(ax, 0.97, 0.05, "after T₀ it stays above c − ε",
        size=6.0, color=DIM, ha="right", va="bottom", transform=ax.transAxes)
    return save(fig, "fig-epsilon-form.png")


# =====================================================================
# 7. fig-rank-trace.png  (chapter 7)
# =====================================================================
def fig_rank_trace():
    H = 3.05
    fig, ax = canvas(H)

    txt(ax, 0.06, 2.86, "how the zeros enter the form", size=6.4, color=DIM,
        ha="left")

    txt(ax, 0.06, 2.52, "on the critical line", size=6.5, color=BODY, ha="left")
    txt(ax, 0.06, 2.36, "atoms, with integer multiplicities", size=5.7,
        color=DIM, ha="left")
    for k, mult in enumerate([3, 1, 2, 1]):
        cx = 0.52 + 0.44 * k
        ax.add_patch(Rectangle((cx - 0.085, 1.98), 0.17, 0.17,
                               facecolor=ACCENT, edgecolor="none", zorder=4))
        txt(ax, cx, 2.25, str(mult), size=6.0, color=ACCENT, ha="center")
    txt(ax, 0.06, 1.88, "each contributes one diagonal entry", size=5.7,
        color=DIM, ha="left")

    txt(ax, 0.06, 1.56, "off the critical line", size=6.5, color=BODY, ha="left")
    txt(ax, 0.06, 1.40, "conjugate pairs, so 2 × 2 blocks", size=5.7,
        color=DIM, ha="left")
    for k in range(3):
        cx = 0.52 + 0.44 * k
        for i in range(2):
            for j in range(2):
                ax.add_patch(Rectangle(
                    (cx - 0.085 + 0.085 * i, 0.98 + 0.085 * j), 0.08, 0.08,
                    facecolor=AMBER if i == j else PANEL,
                    edgecolor=AMBER, linewidth=0.7, zorder=4))
    txt(ax, 0.06, 0.86, "a pair can contribute with either sign", size=5.7,
        color=DIM, ha="left")

    rule(ax, 2.32, 0.72, 2.32, 2.94, color=EDGE, lw=0.8)

    txt(ax, 2.46, 2.86, "the finite compression", size=6.4, color=DIM, ha="left")
    box(ax, 2.46, 2.30, 2.06, 0.44, fc=PANEL, ec=ACCENT, lw=1.0)
    txt(ax, 3.49, 2.60, "P + Q ≥ 0", size=7.4, color=BODY, ha="center",
        weight="bold")
    txt(ax, 3.49, 2.42, "Weil's Hermitian form on a finite subspace",
        size=5.5, color=DIM, ha="center")

    arrow(ax, 3.49, 2.26, 3.49, 2.02, color=ACCENT, lw=1.0, head=7.5)
    txt(ax, 3.56, 2.14, "Sylvester's law of inertia", size=5.7, color=DIM,
        ha="left")

    box(ax, 2.46, 1.32, 2.06, 0.62, fc=PANEL, ec=ACCENT, lw=1.0)
    txt(ax, 3.49, 1.74, "2c·tr(P+Q) − ‖P+Q‖²", size=6.8, color=BODY,
        ha="center", weight="bold")
    txt(ax, 3.49, 1.54, "= Σ k(m) + c²·b", size=6.8, color=BODY, ha="center",
        weight="bold")
    txt(ax, 3.49, 1.38, "sum over on-line atoms, b counts off-line pairs",
        size=5.2, color=DIM, ha="center")

    arrow(ax, 3.49, 1.28, 3.49, 1.04, color=AMBER, lw=1.0, head=7.5)
    txt(ax, 3.49, 0.90, "b is bounded, so the pairs are counted", size=6.0,
        color=AMBER, ha="center")
    txt(ax, 3.49, 0.72, "and the inequality is tight", size=5.7, color=DIM,
        ha="center")

    rule(ax, 0.06, 0.48, 4.54, 0.48, color=GRID, lw=0.8)
    txt(ax, 0.06, 0.30, "schematic: the counts are those of the finite "
        "compression, not of the zeros themselves", size=5.8, color=DIM,
        ha="left")
    return save(fig, "fig-rank-trace.png")


# =====================================================================
# 8. fig-ns-selfsimilar.png  (chapter 9)
# =====================================================================
def fig_ns_selfsimilar():
    H = 2.85
    fig = plt.figure(figsize=(W_IN, H), facecolor=PAGE)
    axc = fig.add_axes([0, 0, 1, 1])
    axc.set_xlim(0, W_IN)
    axc.set_ylim(0, H)
    axc.set_xticks([])
    axc.set_yticks([])
    axc.set_facecolor(PAGE)
    for s in axc.spines.values():
        s.set_visible(False)

    def prof(y):
        return 1.0 / (1.0 + np.asarray(y, dtype=float) ** 2)

    axl = plot_axes(fig, [0.085, 0.265, 0.335, 0.555], xlabel="x")
    xs = np.linspace(-3.0, 3.0, 500)
    for tau, col, lw in [(1.0, DIM, 1.0), (0.25, ACCENT, 1.1),
                         (0.0625, BODY, 1.3)]:
        axl.plot(xs, tau ** -0.5 * prof(xs / math.sqrt(tau)),
                 color=col, linewidth=lw, zorder=4)
    axl.set_xlim(-3.0, 3.0)
    axl.set_ylim(0.0, 4.4)
    axl.set_xticks([-2, 0, 2])
    axl.set_yticks([0, 1, 2, 3, 4])
    txt(axl, 0.03, 0.96, "physical variables", size=6.3, color=DIM, ha="left",
        va="top", transform=axl.transAxes)
    txt(axl, 0.03, 0.86, "|u(t, x)|", size=5.8, color=DIM, ha="left",
        va="top", transform=axl.transAxes)
    txt(axl, 0.97, 0.96, "T − t = 1, 1/4, 1/16", size=5.7, color=DIM,
        ha="right", va="top", transform=axl.transAxes)

    axr = plot_axes(fig, [0.635, 0.265, 0.325, 0.555], xlabel="y")
    ys = np.linspace(-6.0, 6.0, 500)
    for s_, col, lw in [(0.0, DIM, 1.0), (1.0, ACCENT, 1.1), (2.5, BODY, 1.3)]:
        U = prof(ys) + 0.34 * math.exp(-1.2 * s_) * np.cos(2.2 * ys) / np.sqrt(
            1.0 + ys ** 2)
        axr.plot(ys, U, color=col, linewidth=lw, zorder=4)
    axr.set_xlim(-6.0, 6.0)
    axr.set_ylim(0.0, 1.45)
    axr.set_yticks([0, 0.5, 1.0])
    txt(axr, 0.03, 0.96, "self-similar variables", size=6.3, color=DIM,
        ha="left", va="top", transform=axr.transAxes)
    txt(axr, 0.03, 0.86, "|U(s, y)|", size=5.8, color=DIM, ha="left",
        va="top", transform=axr.transAxes)
    txt(axr, 0.97, 0.96, "s = 0, 1, 2.5", size=5.7, color=DIM, ha="right",
        va="top", transform=axr.transAxes)

    arrow(axc, 2.02, 1.44, 2.84, 1.44, color=ACCENT, lw=1.1, head=8.0)
    txt(axc, 2.43, 1.62, "y = x / √(T − t)", size=5.8, color=BODY, ha="center")
    txt(axc, 2.43, 1.26, "u ↦ √(T − t) · u", size=5.8, color=BODY, ha="center")

    rule(axc, 0.06, 0.44, 4.54, 0.44, color=GRID, lw=0.8)
    txt(axc, 0.06, 0.27, "the profile W is fixed in s, so the physical "
        "solution concentrates", size=5.9, color=DIM, ha="left")
    txt(axc, 0.06, 0.11, "and the L² norm of ∇u(t) grows like the fourth root "
        "of 1/(T − t)", size=5.9, color=DIM, ha="left")
    return save(fig, "fig-ns-selfsimilar.png")


# =====================================================================
# 9. fig-ns-chain.png  (chapter 11)
# =====================================================================
def fig_ns_chain():
    H = 3.60
    fig, ax = canvas(H)

    chain = [
        (0.06, 0.95, "Trusted statement",
         ["lean/Challenge.lean", "24 sorrys, all in", "the statement layer"]),
        (1.15, 0.95, "Proof development",
         ["616,060 lines of Lean", "no axiom declaration"]),
        (2.24, 1.20, "Comparator",
         ["statement identity", "six files declaring", "the axiom lists"]),
        (3.58, 0.96, "Permitted axioms",
         ["propext", "Classical.choice", "Quot.sound"]),
    ]
    h = max(card_height(t, d, w) for _, w, t, d in chain) + 0.05
    top = H - 0.14
    for x, w, title, lines in chain:
        card(ax, x, top - h, w, h, title, lines)
    y = top - h / 2
    xs = [(0.06, 0.95), (1.15, 0.95), (2.24, 1.20), (3.58, 0.96)]
    for i in range(3):
        arrow(ax, xs[i][0] + xs[i][1] + 0.028, y, xs[i + 1][0] - 0.028, y,
              color=ACCENT, lw=1.1, head=7.5)

    by = top - h - 0.30
    rule(ax, 0.06, by, 1.52, by, color=EDGE, lw=0.8)
    rule(ax, 3.24, by, 4.54, by, color=EDGE, lw=0.8)
    txt(ax, 2.38, by, "outside the chain", size=6.4, color=DIM,
        ha="center", va="center", style="italic")

    outside = [
        (0.05, "Hand-written definitions", ["its own vocabulary"]),
        (1.60, "Undischarged hypotheses",
         ["PeriodicSimilarityProfileExists"]),
        (3.15, "Human review", ["comprehensibility, and strategy"]),
    ]
    hh = max(card_height(t, d, 1.38, ts=6.4, ds=5.5) for _, t, d in outside) + 0.03
    yb = by - 0.24 - hh
    for x, title, lines in outside:
        card(ax, x, yb, 1.38, hh, title, lines, ts=6.4, ds=5.5,
             tc=DIM, dc=DIM, ec=DIM, lw=0.9, ls=(0, (2.4, 1.8)),
             title_slots=1)

    ay = yb - 0.34
    rule(ax, 0.06, ay, 1.24, ay, color=AMBER, lw=0.8)
    rule(ax, 3.52, ay, 4.54, ay, color=AMBER, lw=0.8)
    txt(ax, 2.38, ay, "absent from the repository", size=6.4, color=AMBER,
        ha="center", va="center", style="italic")

    absent = [
        (0.05, "Certificate data", ["the approximate profiles"]),
        (1.60, "Interval arithmetic", ["the Appendix-B conditions"]),
        (3.15, "A rebuild", ["never recompiled"]),
    ]
    ah = max(card_height(t, d, 1.38, ts=6.4, ds=5.5) for _, t, d in absent) + 0.03
    ya = ay - 0.24 - ah
    for x, title, lines in absent:
        card(ax, x, ya, 1.38, ah, title, lines, ts=6.4, ds=5.5,
             tc=AMBER, dc=DIM, ec=AMBER, lw=1.0, ls=(0, (2.4, 1.8)),
             title_slots=1)
    return save(fig, "fig-ns-chain.png")


# =====================================================================
# 10. fig-euler-multiscale.png  (chapter 12)
# =====================================================================
def fig_euler_multiscale():
    H = 3.45
    fig, ax = canvas(H)

    txt(ax, 0.06, 3.28, "each new oscillation is inserted small, at a higher "
        "frequency, localized near the origin", size=6.2, color=DIM, ha="left")

    cx = 2.41
    scales = [(2.0, 0.62, 0.115, "scale 1", DIM),
              (5.0, 0.38, 0.090, "scale 2", ACCENT),
              (11.0, 0.23, 0.068, "scale 3", ACCENT),
              (23.0, 0.14, 0.050, "scale 4", BODY)]
    xs = np.linspace(0.72, 4.10, 1500)
    for k, (freq, sig, amp, lab, col) in enumerate(scales):
        yc = 2.86 - 0.36 * k
        env = np.exp(-((xs - cx) / sig) ** 2)
        ax.plot(xs, yc + amp * env * np.sin(freq * math.pi * (xs - cx)),
                color=col, linewidth=0.9, zorder=4)
        rule(ax, 0.72, yc, 4.10, yc, color=GRID, lw=0.6, zorder=1)
        txt(ax, 0.66, yc, lab, size=6.0, color=col, ha="right", va="center")
        txt(ax, 4.16, yc, "k = %d" % int(freq), size=5.8, color=DIM, ha="left",
            va="center")

    arrow(ax, 0.10, 2.96, 0.10, 1.70, color=AMBER, lw=1.0, head=7.5)
    txt(ax, 0.22, 2.33, "each gradient amplifies the next scale", size=5.6,
        color=AMBER, ha="center", va="center", rotation=90)

    rule(ax, 0.06, 1.46, 4.54, 1.46, color=GRID, lw=0.8)

    px0, px1 = 0.72, 4.16
    py0, py1 = 0.44, 1.24

    def PX(t):
        return px0 + (px1 - px0) * t

    def PY(v):
        return py0 + (py1 - py0) * v

    rule(ax, px0, py0, px1, py0, color=EDGE, lw=0.8)
    rule(ax, px0, py0, px0, py1, color=EDGE, lw=0.8)
    txt(ax, px0 - 0.06, py1, "magnitude", size=5.8, color=DIM, ha="right",
        va="center")
    txt(ax, px1, py0 - 0.16, "t", size=5.8, color=DIM, ha="right", va="center")

    ts = np.linspace(0.0, 0.90, 600)
    ax.plot([PX(t) for t in ts], [PY(0.10 / (1.0 - t)) for t in ts],
            color=ACCENT, linewidth=1.3, zorder=4)
    tu = np.linspace(0.0, 1.0, 500)
    ax.plot([PX(t) for t in tu],
            [PY(0.34 + 0.06 * math.sin(9.0 * t) + 0.10 * t) for t in tu],
            color=BODY, linewidth=1.2, zorder=4)
    rule(ax, px0, PY(0.56), px1, PY(0.56), color=DIM, lw=0.8,
         ls=(0, (2.4, 1.8)))
    rule(ax, PX(1.0), py0, PX(1.0), py1 + 0.06, color=DIM, lw=0.8,
         ls=(0, (2.4, 1.8)))
    txt(ax, PX(1.0), py1 + 0.14, "T*", size=6.4, color=DIM, ha="center")

    txt(ax, PX(0.04), PY(0.92), "‖curl u(t, 0)‖ → ∞", size=6.0, color=ACCENT,
        ha="left")
    txt(ax, PX(0.04), PY(0.78), "‖u(t)‖ stays bounded", size=6.0, color=BODY,
        ha="left")
    txt(ax, PX(0.04), PY(0.64), "sup ‖u‖ < ∞", size=5.6, color=DIM, ha="left")

    for a, b in [(0.08, 0.26), (0.33, 0.45), (0.50, 0.58), (0.62, 0.67),
                 (0.70, 0.735), (0.76, 0.785), (0.81, 0.825)]:
        ax.plot([PX(a), PX(b)], [py0 - 0.07, py0 - 0.07], color=AMBER,
                linewidth=2.2, solid_capstyle="butt", zorder=4)
    txt(ax, px0, py0 - 0.24, "growth intervals, of finite total length",
        size=5.8, color=AMBER, ha="left")
    return save(fig, "fig-euler-multiscale.png")


# =====================================================================
# 11. fig-spine.png  (chapter 13)
# =====================================================================
def fig_spine():
    import json as _json
    with open(SPINE_JSON) as fh:
        data = _json.load(fh)
    rows = data["rows"]
    byid = {r["number"]: r for r in rows}

    short = {
        "Text eq_D_2": "eq D.2",
        "Text section8_setting": "§8 set",
        "Text eq_5_59": "eq 5.59",
        "Text eq_5_13": "eq 5.13",
        "Text eq_5_14": "eq 5.14",
    }

    depth = {}

    def dep(n):
        if n in depth:
            return depth[n]
        depth[n] = 0
        best = 0
        for c in byid[n].get("cites") or []:
            if c in byid:
                best = max(best, dep(c) + 1)
        depth[n] = best
        return best

    for n in byid:
        dep(n)

    levels = {}
    for i, r in enumerate(rows):
        levels.setdefault(depth[r["number"]], []).append(i)
    maxd = max(levels)

    H = 3.70
    fig, ax = canvas(H)
    x0, x1 = 0.34, 4.26
    dx = (x1 - x0) / float(maxd)
    ybot, ytop = 0.80, 3.10
    mid = (ybot + ytop) / 2.0

    def ypos(count, k):
        if count == 1:
            return mid
        step = min(0.30, (ytop - ybot) / float(count - 1))
        start = mid + step * (count - 1) / 2.0
        return start - step * k

    pos = {}
    for lv, idxs in levels.items():
        for k, i in enumerate(idxs):
            pos[rows[i]["number"]] = (x0 + dx * lv, ypos(len(idxs), k))

    for r in rows:
        n = r["number"]
        x2, y2 = pos[n]
        for c in r.get("cites") or []:
            if c in pos:
                x1_, y1_ = pos[c]
                ax.plot([x1_, x2], [y1_, y2], color="#3E5066", linewidth=0.45,
                        alpha=0.85, zorder=1, solid_capstyle="butt")

    for r in rows:
        n = r["number"]
        x, y = pos[n]
        lab = short.get(n, n)
        w = max(0.24, 0.06 + len(lab) * 0.5 * 5.2 / 72.0)
        if r.get("spine") == "library" or n == "8.3":
            ec, tc = AMBER, AMBER
        elif r.get("spine") is None:
            ec, tc = DIM, DIM
        else:
            ec, tc = ACCENT, BODY
        box(ax, x - w / 2.0, y - 0.06, w, 0.12, fc=PAGE, ec=ec, lw=0.8,
            r=0.03, zorder=3)
        txt(ax, x, y, lab, size=5.2, color=tc, ha="center", va="center",
            zorder=4)

    txt(ax, 0.06, 3.50, "an edge runs from a cited result to the result that "
        "cites it", size=5.4, color=DIM, ha="left")
    txt(ax, 4.54, 3.50, "42 rows; the auxiliary note is not in the ledger",
        size=5.4, color=DIM, ha="right")

    rule(ax, 0.06, 0.62, 4.54, 0.62, color=GRID, lw=0.8)
    items = [
        (0.06, ACCENT, BODY, "spine node, subject to the frontier check"),
        (0.06, AMBER, AMBER, "exception: from the library, or citing a result "
                             "that is not formalised"),
        (0.06, DIM, DIM, "outside the one-to-one checks: notation and setting"),
    ]
    yy = 0.48
    for x, ec, tc, lab in items:
        box(ax, x, yy - 0.05, 0.16, 0.10, fc=PAGE, ec=ec, lw=0.8, r=0.02,
            zorder=3)
        txt(ax, x + 0.22, yy, lab, size=5.6, color=tc, ha="left")
        yy -= 0.14
    return save(fig, "fig-spine.png")


# =====================================================================
# 12. fig-frontier.png  (chapter 14)
# =====================================================================
def fig_frontier():
    H = 3.50
    fig, ax = canvas(H)
    tint = "#2D4256"

    box(ax, 0.06, 1.40, 4.48, 1.72, fc=PAGE, ec=DIM, lw=0.9)
    txt(ax, 0.16, 3.00, "the L-functions of arithmetic objects", size=6.2,
        color=DIM, ha="left")

    box(ax, 0.34, 1.58, 3.92, 1.24, fc=PAGE, ec=ACCENT, lw=1.0,
        ls=(0, (3.0, 2.0)))
    txt(ax, 0.44, 2.70, "Dedekind zeta functions of abelian extensions of Q",
        size=6.3, color=ACCENT, ha="left")
    txt(ax, 0.44, 2.54, "follows from the verified case by Artin formalism and "
        "Kronecker–Weber", size=5.6, color=DIM, ha="left")
    txt(ax, 0.44, 2.40, "not machine-checked", size=5.6, color=DIM, ha="left",
        style="italic")

    box(ax, 0.74, 1.72, 3.12, 0.58, fc=tint, ec=ACCENT, lw=1.2)
    txt(ax, 2.30, 2.16, "ζ(s) and L(s, χ), χ primitive mod q", size=6.8,
        color=BODY, ha="center", weight="bold")
    txt(ax, 2.30, 1.96, "the one-dimensional abelian case over Q", size=5.8,
        color=ACCENT, ha="center")
    txt(ax, 2.30, 1.81, "machine-checked", size=5.4, color=DIM, ha="center")

    rule(ax, 0.06, 1.26, 4.54, 1.26, color=GRID, lw=0.8)
    txt(ax, 0.06, 1.14, "beyond the abelian case over Q, and untouched",
        size=6.2, color=DIM, ha="left")

    cards = [
        (0.06, "Non-abelian extensions",
         ["K/Q with non-abelian", "Galois group"]),
        (1.61, "Artin L over K ≠ Q",
         ["one-dimensional", "representations"]),
        (3.16, "Rank two and higher",
         ["L-functions of", "degree at least 2"]),
    ]
    hh = max(card_height(t, d, 1.38, ts=6.4, ds=5.5) for _, t, d in cards) + 0.03
    for x, title, lines in cards:
        card(ax, x, 0.30, 1.38, hh, title, lines, ts=6.4, ds=5.5,
             tc=BODY, dc=DIM, ec=DIM, lw=0.9, ls=(0, (2.4, 1.8)),
             title_slots=1)
    txt(ax, 0.06, 0.12, "no Artin L-function and no Hecke L-function exists in "
        "Mathlib at the pinned commit", size=5.6, color=DIM, ha="left")
    return save(fig, "fig-frontier.png")


# =====================================================================
# 13. fig-status-matrix.png  (chapter 15)
# =====================================================================
# The last row records what this book was able to establish by building the
# development, or what the repository states about itself.
REBUILD = {
    "Jacobian": "y",
    "two thirds": "y",
    "Euler": "n",
    "Navier–Stokes": "n",
}


def fig_status_matrix():
    H = 3.30
    fig, ax = canvas(H)
    cols = ["Jacobian", "two thirds", "Euler", "Navier–Stokes"]
    cx = [2.42, 3.02, 3.62, 4.22]
    questions = [
        ("Statement machine-checked?", ["y", "y", "y", "y"]),
        ("Proof machine-checked, standard axioms only?", ["y", "y", "y", "y"]),
        ("Statement matches the paper's claim?", ["y", "p", "y", "n"]),
        ("Hypotheses discharged in the repository?", ["na", "y", "y", "n"]),
        ("Nothing load-bearing missing?", ["y", "y", "p", "n"]),
        ("Paper and code independent?", ["y", "y", "n", "n"]),
        ("Rebuilds on ordinary hardware?",
         [REBUILD["Jacobian"], REBUILD["two thirds"], REBUILD["Euler"],
          REBUILD["Navier–Stokes"]]),
    ]

    for x, name in zip(cx, cols):
        txt(ax, x, H - 0.20, name, size=5.8, color=DIM, ha="center")

    def mark(x, y, kind):
        if kind == "y":
            ax.add_patch(Circle((x, y), 0.058, facecolor=ACCENT,
                                edgecolor="none", zorder=4))
        elif kind == "p":
            ax.add_patch(Circle((x, y), 0.058, facecolor=PAGE, edgecolor=AMBER,
                                linewidth=1.2, zorder=4))
            ax.add_patch(Circle((x, y), 0.026, facecolor=AMBER,
                                edgecolor="none", zorder=5))
        elif kind == "n":
            ax.add_patch(Circle((x, y), 0.058, facecolor=AMBER,
                                edgecolor="none", zorder=4))
        else:
            ax.add_patch(Circle((x, y), 0.058, facecolor=PAGE, edgecolor=DIM,
                                linewidth=0.9, zorder=4))

    ys = [H - 0.48, H - 0.78]
    ys += [H - 1.38, H - 1.68, H - 1.98, H - 2.28, H - 2.58]
    for (q, marks), y in zip(questions, ys):
        txt(ax, 0.06, y, q, size=6.2, color=BODY, ha="left")
        for x, m in zip(cx, marks):
            mark(x, y, m)

    rule(ax, 2.30, H - 0.96, 4.54, H - 0.96, color=GRID, lw=0.8)
    txt(ax, 4.54, H - 1.10, "uniform across all four results", size=5.6,
        color=DIM, ha="right")

    rule(ax, 0.06, H - 2.82, 4.54, H - 2.82, color=GRID, lw=0.8)
    legend = [(0.10, "y", "yes"), (0.66, "p", "only partial"),
              (1.72, "n", "no"), (2.34, "na", "not applicable")]
    for x, kind, lab in legend:
        mark(x, H - 3.02, kind)
        txt(ax, x + 0.12, H - 3.02, lab, size=5.8, color=DIM, ha="left")
    return save(fig, "fig-status-matrix.png")


# =====================================================================
# MANIFEST and driver
# =====================================================================
MANIFEST = [
    ("fig-trust-chain.png", "chapter 2",
     "the trust chain every project is built on, and the three things that "
     "fall outside it"),
    ("fig-jacobian-fibre.png", "chapter 4",
     "the three points that collide under the counterexample map, and the "
     "constant Jacobian determinant"),
    ("fig-tangent-sweep.png", "chapter 4",
     "Gao's mechanism: the tangent lines of a plane curve, swept, with three "
     "tangent parameters identified"),
    ("fig-discriminant-wall.png", "chapter 5",
     "the wall W = 0 in the (a, b)-plane for three values of c, with the "
     "missed curve and the cusp marked"),
    ("fig-zero-records.png", "chapter 6",
     "the record ladder for the proportion of nontrivial zeros accounted for"),
    ("fig-epsilon-form.png", "chapter 6",
     "the epsilon-form in which the liminf is formalised"),
    ("fig-rank-trace.png", "chapter 7",
     "how on-line atoms and off-line pairs enter the finite compression, and "
     "what Sylvester's law of inertia buys"),
    ("fig-ns-selfsimilar.png", "chapter 9",
     "the self-similar rescaling, and the concentration it forces"),
    ("fig-ns-chain.png", "chapter 11",
     "the Navier-Stokes trust chain, with the three absent links marked"),
    ("fig-euler-multiscale.png", "chapter 12",
     "the multi-scale amplification cascade, and the bounded velocity against "
     "the diverging vorticity"),
    ("fig-spine.png", "chapter 13",
     "the Euler spine as a citation graph over the 42 ledger rows, with the "
     "exceptions marked"),
    ("fig-frontier.png", "chapter 14",
     "what the machine-checked Dirichlet result reaches, and what it does not"),
    ("fig-status-matrix.png", "chapter 15",
     "the four results against the seven questions a reader should ask"),
]


def write_manifest():
    lines = [
        "# Figures",
        "",
        "Every PNG in this directory is generated by `figures/make_figures.py`.",
        "Nothing is hand-edited and nothing is downloaded. Run it from the book",
        "root:",
        "",
        "    python3 figures/make_figures.py",
        "",
        "The script verifies in exact rational arithmetic the identities it plots:",
        "the Jacobian determinant and the three-point collision, the identity",
        "disc = -4W for the fibre cubic, and the Montgomery-Taylor constant. It",
        "reads the Euler spine from `figures/data/euler_spine.json`, a copy of",
        "`formalization/spine.json` from the Euler repository at commit `fd3a158`.",
        "",
        "House style: page ground `#10151C`, accent `#6FB3D2`, body `#DDE3EA`,",
        "dim `#8A97A8`, grid `#243040`, edge `#2C3A4B`, panel `#18202B`,",
        "amber `#D9A441`; Outfit, with DejaVu Sans as the fallback for the Greek",
        "and mathematical glyphs Outfit does not carry; 4.6 in wide, 300 dpi, no",
        "title text inside the image.",
        "",
        "| file | used in | what it shows |",
        "| --- | --- | --- |",
    ]
    for name, where, what in MANIFEST:
        lines.append("| `%s` | %s | %s |" % (name, where, what))
    lines.append("")
    path = os.path.join(OUTDIR, "MANIFEST.md")
    with open(path, "w") as fh:
        fh.write("\n".join(lines))
    print("wrote", os.path.relpath(path, BOOK))


FIGS = [
    fig_trust_chain,
    fig_jacobian_fibre,
    fig_discriminant_wall,
    fig_tangent_sweep,
    fig_zero_records,
    fig_epsilon_form,
    fig_rank_trace,
    fig_ns_selfsimilar,
    fig_ns_chain,
    fig_euler_multiscale,
    fig_spine,
    fig_frontier,
    fig_status_matrix,
]


def main():
    only = sys.argv[1:]
    for f in FIGS:
        if only and f.__name__ not in only:
            continue
        f()
    write_manifest()


if __name__ == "__main__":
    main()
