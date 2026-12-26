"""Five vases: centre of each slice, axis fitted with the wall slope included (axis_model.py) from rows outside the handle band, against the old straight line.
Then the band between the handles, per vase: averaged shape (same measure as handle_band_check.py, 10 mm clear) and single-height max-min (as the dial gauge),
about: old line axis; corrected axis; corrected axis from rows below only; from rows above only; the band's own best centre."""
import json, warnings, numpy as np, handle_side as h, handle_band as B, axis_model as M
from scipy.ndimage import median_filter
warnings.filterwarnings('ignore'); R = {r['name']: r for r in json.load(open(B.D + 'band.json.tmp'))}; T = [__doc__, '']
for n in ('Vase', 'Vase-1', 'Vase-2', 'Vase-3', 'Vase-5'):
    G = np.load(B.D + n + '.npy'); N = len(G); I = np.arange(N); L, E = h.lugs(G); k = np.isfinite(np.array(R[n]['prof'], float)); bad = np.where(~k)[0]; J = np.arange(360)
    d = np.array([np.min(np.minimum(abs(i - bad), 360 - abs(i - bad))) for i in J]) * np.radians(1) * R[n]['r'] + 3
    core = np.max([(E[:, h.dist(c) < 6] > 2).mean(1) for c, _, _ in L], 0) > .5; b0, b1 = np.where(core)[0][[0, -1]]; X = np.full(N, np.nan); Y = X.copy(); r = X.copy()
    for i in I:
        g = np.isfinite(G[i]) & (np.abs(G[i] - np.nanmedian(G[i])) < 1.5)
        if g.sum() < 200: continue
        c = h.fit(G[i], g, h.C2)
        if c is not None: r[i], X[i], Y[i] = c[0], c[1], c[2]
    z = I * h.DZ; r0, rp = M.slope(r, h.DZ); out = np.isfinite(X) & ((I < b0 - 8) | (I > b1 + 8)); w = np.where(out)[0]; out[w[:8]] = out[w[-8:]] = False
    kk = out.copy()
    for _ in range(8): px, py = np.polyfit(z[kk], X[kk], 1), np.polyfit(z[kk], Y[kk], 1); e = np.hypot(X - np.polyval(px, z), Y - np.polyval(py, z)); kk = out & (e < max(.02, 3 * np.nanmedian(e[kk])))
    ax = {'old straight line': (np.polyval(px, z), np.polyval(py, z))}; q = M.fit(z, r0, rp, X, Y, out); ax['corrected'] = q[:2]
    T.append(f'{n}: slice centres off the axis (median, rows outside the band): straight line {np.nanmedian(e[out])*1e3:.0f} um, corrected {np.median(q[3][out])*1e3:.0f} um; leftover tilt of the grid {q[2]:.2f} deg; band {b0*h.DZ:.0f}-{b1*h.DZ:.0f} of {N*h.DZ:.0f} mm; slope there {np.degrees(np.arctan(rp[b0])):.0f} to {np.degrees(np.arctan(rp[b1])):.0f} deg')
    for t, u in (('rows below only', I < b0 - 8), ('rows above only', I > b1 + 8)):
        if (out & u).sum() > 25: ax[t] = M.fit(z, r0, rp, X, Y, out & u)[:2]
    ax['band own centre'] = None; W = d >= 10; H = b1 - b0 - 2
    for t, c in ax.items():
        P = G if c is None else G - np.outer(c[0], np.cos(h.A)) - np.outer(c[1], np.sin(h.A)); D = lambda i0, i1: np.nanmedian(P[i0:i1] - np.nanmedian(P[i0:i1][:, W], 1)[:, None], 0)
        def sm(p):
            x = median_filter(np.where(np.isfinite(p) & k, p, np.nanmedian(p[W])), 9, mode='wrap')
            if c is None: x = x - h.C1 @ np.linalg.lstsq(h.C1[W], x[W], rcond=None)[0]
            return np.ptp(np.percentile(x[W], [2, 98])) * 1e3, x
        s, x = sm(D(b0 + 1, b1)); rs = [sm(D(a, a + H))[0] for a in range(w[8], w[-8] - H, max(2, H // 2)) if out[a:a + H].all()]
        lab = ((J - L[0][0]) % 360) < ((L[1][0] - L[0][0]) % 360); V = d >= 6; one = []
        for i in range(b0 + 2, b1 - 1):
            g = V & np.isfinite(P[i])
            if g.sum() < .8 * V.sum(): continue
            y = median_filter(np.where(g, P[i], np.nanmedian(P[i][g])), 5, mode='wrap')
            if c is None: y = y - h.C1 @ np.linalg.lstsq(h.C1[g], y[g], rcond=None)[0]
            one.append(np.ptp(y[g]))
        T.append(f'    {t:18s} averaged: band {s:4.0f} um, rest {np.median(rs):4.0f} um, ratio {s/np.median(rs):4.1f} | side A - side B {1e3*(np.median(x[W & lab])-np.median(x[W & ~lab])):+5.0f} um | single height {np.median(one):.2f} mm ({min(one):.2f}-{max(one):.2f})')
open('docs/machines/review/axis_check.txt', 'w').write('\n'.join(T) + '\n'); print('\n'.join(T[2:]))
