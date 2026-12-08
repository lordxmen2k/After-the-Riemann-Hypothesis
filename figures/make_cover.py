import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from math import comb

# ---------------------------------------------------------------- fonts
for f in ['Outfit-Regular.ttf', 'Outfit-Bold.ttf', 'Outfit-Light.ttf']:
    font_manager.fontManager.addfont('/workspace/alpoge-book/fonts/' + f)
plt.rcParams['font.family'] = 'Outfit'

# --------------------------------------------------------------- palette
# These mirror the named tokens in source/preamble.tex.
PAGEBG = '#10151C'
ACCENT = '#6FB3D2'
BODY   = '#DDE3EA'
DIM    = '#8A97A8'
GRID   = '#243040'
EDGE   = '#2C3A4B'
PANEL  = '#18202B'
AMBER  = '#D9A441'

# ------------------------------------------------- zeta on the critical line
# Borwein's algorithm needs the term count to grow with the height; n = 40 is
# accurate near t = 14 and drifts by t = 50. The coefficients are built once.
N_TERMS = 150
_d = np.array([sum(comb(N_TERMS, i) for i in range(k + 1)) for k in range(N_TERMS + 1)], dtype=float)
_dn = _d[N_TERMS]
_k = np.arange(N_TERMS)
_coef = (_d[:N_TERMS] - _dn) / _dn
_signs = (-1.0) ** _k


def borwein_eta(s):
    return -np.sum(_coef * _signs / (_k + 1.0) ** s)


def zeta(s):
    return borwein_eta(s) / (1 - 2.0 ** (1 - s))


def log_gamma(z):
    z = complex(z)
    res = (z - 0.5) * np.log(z) - z + 0.5 * np.log(2 * np.pi)
    for k, b in enumerate([1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6], start=1):
        res += b / (2 * k * (2 * k - 1) * z ** (2 * k - 1))
    return res


def theta(t):
    return np.imag(log_gamma(0.25 + 0.5j * t)) - 0.5 * t * np.log(np.pi)


def Zfun(t):
    return float(np.real(np.exp(1j * theta(t)) * zeta(0.5 + 1j * t)))


def find_zeros(t0, t1, step=0.02):
    ts = np.arange(t0, t1, step)
    vals = [Zfun(t) for t in ts]
    roots = []
    for i in range(len(ts) - 1):
        if vals[i] == 0.0 or vals[i] * vals[i + 1] < 0:
            a, b = ts[i], ts[i + 1]
            fa = vals[i]
            for _ in range(60):
                m = 0.5 * (a + b)
                fm = Zfun(m)
                if fa * fm <= 0:
                    b = m
                else:
                    a, fa = m, fm
            roots.append(0.5 * (a + b))
    return roots


print('sanity checks on the zeta implementation:')
print('  zeta(2)  = %r   (pi^2/6 = %r)' % (zeta(2.0), np.pi ** 2 / 6))
print('  zeta(0)  = %r   (-1/2)' % zeta(0.0))
print('  zeta(-1) = %r   (-1/12)' % zeta(-1.0))

gammas = find_zeros(10.0, 52.0)

known = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062,
         37.586178, 40.918719, 43.327073, 48.005151, 49.773832]
worst = max(abs(g - k) for g, k in zip(gammas, known))
print('first %d computed ordinates, worst difference from the tabulated'
      ' values: %.2e' % (len(known), worst))

# ------------------------------------------------------------------ canvas
# 6 x 9 in at 300 dpi, matching the trim size. The four motifs occupy a 2 x 2
# grid; the top and bottom bands are left clear for the title block and the
# author line, and are darkened by a scrim baked into the PNG.
fig = plt.figure(figsize=(6, 9), dpi=300, facecolor=PAGEBG)

CELL_W = 0.38
CELL_H = 0.22
X0, X1 = 0.09, 0.53
Y0, Y1 = 0.21, 0.48
ASPECT = (CELL_W * 6.0) / (CELL_H * 9.0)   # physical aspect of one cell


def cell(x, y):
    ax = fig.add_axes([x, y, CELL_W, CELL_H], facecolor=PAGEBG)
    ax.set_aspect('equal')
    ax.axis('off')
    return ax


def frame(ax, xc, yc, xr):
    """Set limits whose ratio matches the cell, so the equal-aspect box fills it."""
    yr = xr / ASPECT
    ax.set_xlim(xc - xr / 2.0, xc + xr / 2.0)
    ax.set_ylim(yc - yr / 2.0, yc + yr / 2.0)


# 1. Jacobian. The tangent lines of a plane curve, swept: the envelope is the
#    curve itself, which is the mechanism behind the counterexample.
ax = cell(X0, Y1)
for t in np.linspace(-1.15, 1.15, 26):
    x = np.array([-1.5, 1.5])
    ax.plot(x, t * t + 2 * t * (x - t), color=ACCENT, lw=0.45, alpha=0.55,
            solid_capstyle='round')
xx = np.linspace(-1.15, 1.15, 300)
ax.plot(xx, xx * xx, color=AMBER, lw=1.15)
frame(ax, 0.0, 0.90, 3.0)

# 2. Zeta. The critical strip, the critical line, and the first ten computed
#    ordinates. The strip is drawn as two boundary rules rather than a filled
#    band, so it does not read as a panel.
ax = cell(X1, Y1)
ax.axhline(0.30, color=GRID, lw=0.6)
ax.axhline(0.70, color=GRID, lw=0.6)
ax.axhline(0.50, color=ACCENT, lw=0.9)
g = np.array(gammas)
gx = 0.08 + 0.84 * (g - g.min()) / (g.max() - g.min())
ax.scatter(gx, np.full_like(gx, 0.50), s=11, color=AMBER, zorder=5, linewidths=0)
frame(ax, 0.5, 0.50, 1.0)

# 3. Navier-Stokes. Nested self-similar profiles, each a rescaled copy of the
#    last, concentrating on a single point.
ax = cell(X0, Y0)
xi = np.linspace(-1.0, 1.0, 400)
base = np.exp(-xi * xi) * (1 - 0.35 * xi)
for k in range(8):
    lam = 0.78 ** k
    ax.plot(xi * lam, base * lam, color=ACCENT, lw=0.45 + 0.09 * k,
            alpha=0.32 + 0.085 * k)
ax.scatter([0.0], [0.0], s=15, color=AMBER, zorder=5, linewidths=0)
frame(ax, 0.0, 0.85, 2.4)

# 4. Euler. A plane wave stretched by a straining flow, with the vorticity
#    concentrating at the origin.
ax = cell(X1, Y0)
for k in range(9):
    y0 = -0.9 + 0.225 * k
    ax.plot([-1.5, 1.5], [y0 - 0.16, y0 + 0.16], color=GRID, lw=0.55)
xs = np.linspace(-1.4, 1.4, 700)
ax.plot(xs, 0.32 * np.sin(5.0 * xs + 1.8 * xs * xs) * np.exp(-0.15 * xs * xs),
        color=ACCENT, lw=1.05)
ax.scatter([0.0], [0.0], s=15, color=AMBER, zorder=5, linewidths=0)
frame(ax, 0.0, 0.0, 3.0)

# ------------------------------------------- baked scrim behind the text bands
ax = fig.add_axes([0, 0, 1, 1], facecolor=PAGEBG)
ax.axis('off')
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ny = 2700
yy = np.linspace(0, 1, ny)
alpha = np.full(ny, 0.06)
top = yy > 0.72
alpha[top] = np.clip((yy[top] - 0.72) / 0.16, 0, 1) * 0.94 + 0.06
bot = yy < 0.17
alpha[bot] = np.clip((0.17 - yy[bot]) / 0.12, 0, 1) * 0.94 + 0.06
alpha = np.clip(alpha, 0, 1)
img = np.zeros((ny, 1, 4))
rgb = np.array([int(PAGEBG[i:i + 2], 16) / 255.0 for i in (1, 3, 5)])
img[:, :, 0] = rgb[0]
img[:, :, 1] = rgb[1]
img[:, :, 2] = rgb[2]
img[:, :, 3] = alpha[:, None]
ax.imshow(img, extent=[0, 1, 0, 1], aspect='auto', zorder=10,
          interpolation='bilinear')

fig.savefig('/workspace/alpoge-book/figures/cover.png', dpi=300,
            facecolor=PAGEBG, edgecolor='none')
print('wrote figures/cover.png')
