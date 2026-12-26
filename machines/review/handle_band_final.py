"""FINAL version of the between-handle measurement (replaces the numbers of handle_band.py / handle_band_check.py, whose "rest" was the median over
several windows, which smooths bumps out and made the contrast too large). Axis with wall slope included (axis_model.py), from rows outside the band.
One window = as tall as the band, averaged over its height; the band and every other window are treated the same way: same angles, 10 mm clear of the
handles, 9 degree median, spread = 2nd-98th percentile of the wall's distance SQUARE TO THE WALL (radial x cos slope), um.
Also with each window given its own best centre, and the single-height max-min (mm, square to the wall) a dial gauge would read."""
import json, os, warnings, numpy as np, handle_side as h, handle_band as B, axis_model as M
from scipy.ndimage import median_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
warnings.filterwarnings('ignore'); R = {r['name']: r for r in json.load(open(B.D + 'band.json.tmp'))}; T = [__doc__, '']; here = os.path.dirname(os.path.abspath(__file__))
fg, axs = plt.subplots(5, 1, figsize=(9, 6.6), sharex=True); J = np.arange(360)
for a, n in zip(axs, ('Vase', 'Vase-1', 'Vase-2', 'Vase-3', 'Vase-5')):
    G = np.load(B.D + n + '.npy'); N = len(G); I = np.arange(N); L, E = h.lugs(G); k = np.isfinite(np.array(R[n]['prof'], float)); bad = np.where(~k)[0]
    d = np.array([np.min(np.minimum(abs(i - bad), 360 - abs(i - bad))) for i in J]) * np.radians(1) * R[n]['r'] + 3; W = d >= 10
    core = np.max([(E[:, h.dist(c) < 6] > 2).mean(1) for c, _, _ in L], 0) > .5; b0, b1 = np.where(core)[0][[0, -1]]; X = np.full(N, np.nan); Y = X.copy(); r = X.copy()
    for i in I:
        g = np.isfinite(G[i]) & (np.abs(G[i] - np.nanmedian(G[i])) < 1.5); c = h.fit(G[i], g, h.C2) if g.sum() > 200 else None
        if c is not None: r[i], X[i], Y[i] = c[:3]
    z = I * h.DZ; r0, rp = M.slope(r, h.DZ); out = np.isfinite(X) & ((I < b0 - 8) | (I > b1 + 8)); w = np.where(out)[0]; out[w[:8]] = out[w[-8:]] = False
    cx, cy, *_ = M.fit(z, r0, rp, X, Y, out); cs = 1 / np.sqrt(1 + np.median([np.gradient(np.where(np.isfinite(G[:, q]), G[:, q], np.nanmedian(G[:, q])), h.DZ) for q in J[W][::9]], 0)**2); cs = median_filter(cs, 9)
    P = (G - np.outer(cx, np.cos(h.A)) - np.outer(cy, np.sin(h.A))); P = (P - np.nanmedian(P[:, W], 1)[:, None]) * cs[:, None]; H = b1 - b0 - 2
    def win(i0):
        p = np.nanmedian(P[i0:i0 + H], 0); x = median_filter(np.where(np.isfinite(p) & k, p, np.nanmedian(p[W])), 9, mode='wrap') * 1e3; y = x - h.C1 @ np.linalg.lstsq(h.C1[W], x[W], rcond=None)[0]; s = lambda v: np.ptp(np.percentile(v[W], [2, 98])); return x, s(x), s(y)
    def single(rows):
        o = []
        for i in rows:
            g = (d >= 6) & np.isfinite(P[i])
            if g.sum() > .8 * (d >= 6).sum(): o.append(np.ptp(median_filter(np.where(g, P[i], np.nanmedian(P[i][g])), 5, mode='wrap')[g]))
        return np.array(o)
    x, s, c = win(b0 + 1); S = [(i, *win(i)[1:]) for i in range(w[8], w[-8] - H, max(2, H // 3)) if out[i:i + H].all()]; S = np.array(S); lo, hi = S[S[:, 0] < b0], S[S[:, 0] > b1]; f = lambda q, j: f'{np.median(q[:, j]):.0f} (max {q[:, j].max():.0f}, {len(q)} windows)' if len(q) else 'none'
    ss, so = single(range(b0 + 2, b1 - 1)), single(np.where(out)[0])
    T.append(f'{n}: band {b0*h.DZ:.0f}-{b1*h.DZ:.0f} of {N*h.DZ:.0f} mm, wall {np.degrees(np.arccos(cs[b0:b1].max())):.0f}-{np.degrees(np.arccos(cs[b0:b1].min())):.0f} deg from upright\n    body axis : band {s:.0f} um | below {f(lo,1)} | above {f(hi,1)} | ratio to median of all {s/np.median(S[:,1]):.1f}, to the WORST other window {s/S[:,1].max():.1f}\n    own centre: band {c:.0f} um | below {f(lo,2)} | above {f(hi,2)} | ratio {c/np.median(S[:,2]):.1f}, to worst {c/S[:,2].max():.1f}\n    single height: band {np.median(ss):.2f} mm ({ss.min():.2f}-{ss.max():.2f}) | other heights {np.median(so):.2f} ({np.percentile(so,5):.2f}-{np.percentile(so,95):.2f})')
    m = lambda v: np.where(W, v, np.nan); j = [int(lo[-1, 0])] + ([int(hi[0, 0])] if len(hi) else [])
    for t, (i, col) in enumerate(zip(j, ('#2b6cb0', '#38a169'))): a.plot(m(win(i)[0]), c=col, lw=1.3, label=('just below the handles', 'just above')[t])
    a.plot(m(x), c='#c53030', lw=1.5, label='between the handles'); a.axhline(0, c='#aaa', lw=.6); a.set_ylim(-420, 420); a.set_yticks([-300, 0, 300]); a.set_ylabel('um'); a.tick_params(labelsize=10); a.text(.005, .06, 'PV001' if n == 'Vase' else n, transform=a.transAxes, fontsize=11, weight='bold')
axs[0].legend(ncol=3, fontsize=10, loc='upper right'); axs[-1].set_xlabel('degrees round the vase (gaps = handles)', fontsize=11); plt.tight_layout(); plt.savefig(here + '/handle_band.png', dpi=170); open(here + '/handle_band_final.txt', 'w').write('\n'.join(T) + '\n'); print('\n'.join(T[2:]))
