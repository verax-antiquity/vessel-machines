"""Block or freehand between the handles? Each side of the band is given its OWN best arc (own centre and radius: 3 numbers per side).
A guided block or full guide leaves each side a clean arc, whatever its depth, so what is left should be as small as on the body treated the same way.
Freehand work leaves lumps. left = rms after the arc (um), band against same-size body windows, sides A and B; bow = how far the side's
middle stands proud of (+) or below (-) a body-centred circle through its ends (um); repeat = correlation of what is left between the lower and upper half of the band
(1 = same all the way up, as a tall straight block gives; body windows alongside). Everything square to the wall, 10 mm clear of handles."""
import json, os, warnings, numpy as np, handle_side as h, handle_band as B, axis_model as M
from scipy.ndimage import median_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
warnings.filterwarnings('ignore'); R = {r['name']: r for r in json.load(open(B.D + 'band.json.tmp'))}; T = [__doc__, '']; here = os.path.dirname(os.path.abspath(__file__))
J = np.arange(360)
for n in ('Vase', 'Vase-1', 'Vase-2', 'Vase-3', 'Vase-5'):
    G = np.load(B.D + n + '.npy'); N = len(G); I = np.arange(N); L, E = h.lugs(G); k = np.isfinite(np.array(R[n]['prof'], float)); bad = np.where(~k)[0]
    d = np.array([np.min(np.minimum(abs(i - bad), 360 - abs(i - bad))) for i in J]) * np.radians(1) * R[n]['r'] + 3; W = d >= 10
    core = np.max([(E[:, h.dist(c) < 6] > 2).mean(1) for c, _, _ in L], 0) > .5; b0, b1 = np.where(core)[0][[0, -1]]; X = np.full(N, np.nan); Y = X.copy(); r = X.copy()
    for i in I:
        g = np.isfinite(G[i]) & (np.abs(G[i] - np.nanmedian(G[i])) < 1.5); c = h.fit(G[i], g, h.C2) if g.sum() > 200 else None
        if c is not None: r[i], X[i], Y[i] = c[:3]
    z = I * h.DZ; r0, rp = M.slope(r, h.DZ); out = np.isfinite(X) & ((I < b0 - 8) | (I > b1 + 8)); w = np.where(out)[0]; out[w[:8]] = out[w[-8:]] = False
    cx, cy, *_ = M.fit(z, r0, rp, X, Y, out); cs = 1 / np.sqrt(1 + np.median([np.gradient(np.where(np.isfinite(G[:, q]), G[:, q], np.nanmedian(G[:, q])), h.DZ) for q in J[W][::9]], 0)**2); cs = median_filter(cs, 9)
    P = (G - np.outer(cx, np.cos(h.A)) - np.outer(cy, np.sin(h.A))); P = (P - np.nanmedian(P[:, W], 1)[:, None]) * cs[:, None]; H = b1 - b0 - 2
    lab = ((J - L[0][0]) % 360) < ((L[1][0] - L[0][0]) % 360)
    def side(i0, n, g):
        p = np.nanmedian(P[i0:i0 + n], 0); x = median_filter(np.where(np.isfinite(p) & k, p, np.nanmedian(p[W])), 9, mode='wrap')[g] * 1e3; A = h.C1[g]; e = x - A @ np.linalg.lstsq(A, x, rcond=None)[0]
        t = np.unwrap(h.A[g]); t = t if np.ptp(t) < 4 else np.unwrap(np.where(h.A[g] > np.pi, h.A[g] - 2 * np.pi, h.A[g])); q = (t - t.mean()) / (np.ptp(t) / 2); b = -np.polyfit(q, x, 2)[0]
        return np.sqrt(np.mean(e**2)), b, e
    T.append(n)
    for nm, g in (('A', W & lab), ('B', W & ~lab)):
        l, b, _ = side(b0 + 1, H, g); st = [i for i in range(w[8], w[-8] - H, max(2, H // 3)) if out[i:i + H].all()]; o = [side(i, H, g) for i in st]; ol = np.array([q[0] for q in o]); m = H // 2
        rp2 = lambda i: np.corrcoef(side(i, m, g)[2], side(i + m, m, g)[2])[0, 1]
        T.append(f'  side {nm} ({g.sum()} deg): left {l:4.0f} | body {np.median(ol):3.0f} (max {ol.max():.0f}) | x{l/np.median(ol):.1f} | bow {b:+5.0f}, body {np.median([q[1] for q in o]):+4.0f} (max {max(abs(q[1]) for q in o):.0f}) | repeat {rp2(b0+1):+.2f}, body {np.median([rp2(i) for i in st]):+.2f}')
open(here + '/band_block_or_hand.txt', 'w').write('\n'.join(T) + '\n'); print('\n'.join(T[2:]))
