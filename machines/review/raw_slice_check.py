"""Second, separate code for the wall between the handles: points sampled over the raw mesh, thin slices, own circle fits and axis.
Works for Vase-1 and Vase-5 (and PV001 with the first version). NOT for Vase-3: its axis is a straight line through slice centres, which
drifts away on squat vases (see axis_model.py); use handle_band_final.py there."""
import sys, numpy as np, warnings
from stonevessel.bowl import load
from scipy.ndimage import median_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
warnings.filterwarnings('ignore'); W = sys.argv[1]; out = []; 
def circ(x, y):
    k = np.ones(len(x), bool)
    for _ in range(12):
        A = np.c_[2 * x[k], 2 * y[k], np.ones(k.sum())]; a, b, c = np.linalg.lstsq(A, x[k]**2 + y[k]**2, rcond=None)[0]; r = np.sqrt(c + a * a + b * b); e = np.hypot(x - a, y - b) - r; k = np.abs(e) < max(.06, 2.5 * 1.48 * np.median(np.abs(e[k])))
    return a, b, r, k.mean()
def run(tag, V, plot=None):
    # outer surface only: outermost vertex per 1 degree x 0.5 mm cell, about a rough axis; axis refined 4 times
    V = V - [0, 0, V[:, 2].min()]   # start: circle through the widest points of low slices, handles rejected
    hh = V[:, 2].max(); cc = []
    for f0 in np.arange(.2, .55, .05):
        q = V[np.abs(V[:, 2] - f0 * hh) < .25][:, :2]; c0 = (q.min(0) + q.max(0)) / 2
        for _ in range(4): th = np.degrees(np.arctan2(*(q - c0).T[::-1])).astype(int) % 360; rr = np.hypot(*(q - c0).T); mm = np.zeros(360); np.maximum.at(mm, th, rr); u = rr > mm[th] - .3; x, y, R, fr = circ(*q[u].T); c0 = np.array([x, y])
        cc.append([x, y])
    V = V - [*np.median(cc, 0), 0]
    for it in range(5):
        z, t = V[:, 2], np.degrees(np.arctan2(V[:, 1], V[:, 0])) % 360; r = np.hypot(V[:, 0], V[:, 1]); nz = int(z.max() / .5) + 1; G = np.full((nz, 360), np.nan); zi = (z / .5).astype(int); ti = t.astype(int) % 360
        mx = np.full((nz, 360), -1.); np.maximum.at(mx, (zi, ti), r); o = r > mx[zi, ti] - .6
        cell = zi[o] * 360 + ti[o]; od = np.argsort(cell); c, i0 = np.unique(cell[od], return_index=True); med = [np.median(q) for q in np.split(r[o][od], i0[1:])]; G.flat[c] = med
        a = np.radians(np.arange(360) + .5); lug = np.zeros(nz, bool); C = []
        for i in range(nz):
            g = np.isfinite(G[i]); 
            if g.sum() < 300: continue
            lug[i] = np.mean(G[i][g] - np.median(G[i][g]) > 2) > .06
        L = np.where(lug)[0]; z0, z1 = np.percentile(L, [5, 95]) if len(L) else (0, 0)
        for i in range(8, nz - 12):
            g = np.isfinite(G[i])
            if g.sum() < 300 or z0 - 8 <= i <= z1 + 8: continue
            x, y, R, f = circ(G[i][g] * np.cos(a[g]), G[i][g] * np.sin(a[g]))
            if f > .5: C.append((i * .5 + .25, x, y))
        if len(C) < 20: print('DEBUG', it, len(C), 'lug rows', z0, z1, lug.sum(), 'filled', np.isfinite(G).sum(1)[::10], 'R', np.nanmedian(G, 1)[::10].round(1), 'ptp', np.nanpercentile(G, 90, 1)[::10].round(1) - np.nanpercentile(G, 10, 1)[::10].round(1))
        C = np.array(C); k = np.ones(len(C), bool)
        for _ in range(6): p = [np.polyfit(C[k, 0], C[k, j], 1) for j in (1, 2)]; e = np.hypot(*(C[:, j] - np.polyval(p[j - 1], C[:, 0]) for j in (1, 2))); k = e < max(.03, 3 * np.median(e))
        d = np.array([p[0][0], p[1][0], 1]); tilt = np.degrees(np.arccos(1 / np.linalg.norm(d))); d /= np.linalg.norm(d); V = V - [p[0][1], p[1][1], 0]; v = np.cross([0, 0, 1], d); 
        if np.linalg.norm(v) > 1e-9: K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); Rm = (np.eye(3) + K + K @ K / (1 + d[2])).T; V = V @ Rm.T
    out.append(f'\n{tag}: axis steps settled to {tilt:.3f} deg; centres off the axis, median {np.median(e)*1e3:.0f} um; handle rows {z0*.5:.1f}-{z1*.5:.1f} of {nz*.5:.1f} mm'); out.append('  z mm  R mm slope | radial: both  sideA sideB  offset A-B  free centre | square to wall: both  free centre')
    m = int((z0 + z1) / 2); H = np.nanmedian(G[int(z0) + 2:int(z1) - 1], 0); lm = (H - np.nanmedian(H) > .9); 
    ex = lm.copy(); w = int(np.ceil(np.degrees(8 / np.nanmedian(H)))); 
    for q in range(-w, w + 1): ex |= np.roll(lm, q)
    lab = np.zeros(360, int); st = np.where(ex & ~np.roll(ex, -1))[0]
    runs = sorted(((np.where(np.roll(ex, -s - 1))[0][0], s + 1) for s in st), reverse=True)[:2]
    for n, (ln, s) in enumerate(runs): lab[(s + np.arange(ln)) % 360] = n + 1
    Rm = np.array([np.nanmedian(G[i][lab > 0]) for i in range(nz)]); P = {}
    for i in list(range(int(z0) - 24, int(z0) - 3, 6)) + list(range(int(z0) + 1, int(z1), 2)) + list(range(int(z1) + 5, nz - 6, 4)):
        q = G[i]; g = (lab > 0) & np.isfinite(q)
        if g.sum() < .8 * (lab > 0).sum(): continue
        x = median_filter(np.where(g, q, np.nanmedian(q[g])), 7, mode='wrap'); sl = np.arctan((Rm[i + 3] - Rm[i - 3]) / 3.); A, B = x[g & (lab == 1)], x[g & (lab == 2)]; M = np.c_[np.ones(g.sum()), np.cos(a[g]), np.sin(a[g])]; fr = np.ptp(x[g] - M @ np.linalg.lstsq(M, x[g], rcond=None)[0]); cs = np.cos(sl); P[i] = np.where(g, x - np.median(x[g]), np.nan)
        out.append(f"{'  H ' if z0 <= i <= z1 else '    '}{i*.5:5.1f} {Rm[i]:5.1f} {np.degrees(sl):5.0f} |  {np.ptp(x[g]):5.2f}  {np.ptp(A):5.2f} {np.ptp(B):5.2f}  {np.median(A)-np.median(B):+5.2f}  {fr:5.2f} |  {np.ptp(x[g])*cs:5.2f}  {fr*cs:5.2f}")
    if plot is not None:
        E = G - Rm[:, None]; plot.imshow(np.where(np.isfinite(E), E, np.nan), origin='lower', aspect='auto', vmin=-.4, vmax=.4, cmap='RdBu_r', extent=[0, 360, 0, nz * .5]); plot.set_title(tag); [plot.axvline(k, c='k', lw=.4) for k in np.where(np.diff(lab) != 0)[0]]
N = {'v3': ('Vase-3', 'oor2/Vase-3_tilt_aligned.stl'), 'v3raw': ('Vase-3, scan frame start', 'x/old/Vase-3.stl'), 'v5': ('Vase-5 (check)', 'x/old/Vase-5.stl'), 'v1': ('Vase-1 (check)', 'x/old/Vase-1.stl')}
import trimesh; t, p = N[sys.argv[2]]; M0 = trimesh.load(W + '/' + p, force='mesh'); M0.apply_scale(25.4 if M0.extents[2] < 10 else 1); V = np.asarray(trimesh.sample.sample_surface(M0, 2500000, seed=1)[0], float); out.append(f'{len(M0.vertices)} mesh vertices, median edge {np.median(M0.edges_unique_length):.2f} mm')
f, x = plt.subplots(figsize=(10, 3.7)); run(t, V, x); plt.tight_layout(); plt.savefig(f'{W}/hs/v3chk_{sys.argv[2]}.png', dpi=75)
open(f'machines/review/raw_slice_check_{sys.argv[2]}.txt', 'w').write(__doc__ + '\n'.join(out) + '\n'); print('\n'.join(out))
