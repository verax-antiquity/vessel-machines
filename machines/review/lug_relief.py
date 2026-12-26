"""Relief of the outer wall round one handle, unrolled (0.25 mm cells), minus a broad smooth surface: light = proud, dark = cut in. Second row: open wall 90 deg away, same heights.
Also prints the direction-of-lines share (see lug_marks.py) for strips further and further from the handle foot, so a rounded corner cannot fake it.
usage: lug_relief.py NAME MESH OUT.npz LUG [aligned]"""
import sys, json, numpy as np, trimesh, handle_side as h, lug_sides as LS, lug_marks as K
from scipy.ndimage import gaussian_filter
n, mesh, out, li = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); d = json.load(open(out.replace('_rel%d.npz' % li, '_lm.json'))); G = np.load(out.replace('_rel%d.npz' % li, '.npy')); L, E = h.lugs(G); L = [q for q in L if q[2] > 4]
m = LS.LOAD(mesh, len(sys.argv) > 5); m.apply_scale(25.4 if m.extents[2] < 10 else 1); m.apply_translation([0, 0, -m.bounds[0, 2]]); P, fi = trimesh.sample.sample_surface(m, 9000000, seed=1); N = m.face_normals[fi]; r = np.hypot(P[:, 0], P[:, 1]); o = (N[:, :2] * P[:, :2]).sum(1) / np.maximum(r, 1e-9) > .3; P, r = P[o], r[o]; th = np.degrees(np.arctan2(P[:, 1], P[:, 0])) % 360
c, w, _ = L[li]; rows = np.where((E[:, h.dist(c) < 6] > 1.5).mean(1) > .6)[0]; z0, z1 = rows[0] * h.DZ, (rows[-1] + 1) * h.DZ; R = float(np.nanmedian(G[rows][:, h.dist(c) > 45])); K.D = .25; o = {}
for t, a in (('lug', c), ('open', c + 90)):
    s = np.radians((th - a + 180) % 360 - 180) * R; k = (np.abs(s) < 34) & (P[:, 2] > z0 - 18) & (P[:, 2] < z1 + 18); M = K.gmap(s[k], P[k, 2], r[k] * 1e3, (-34, 34), (z0 - 18, z1 + 18)); f = np.isfinite(M); X = np.where(f, M, 0)
    e = [q['edge'] * np.pi / 180 * R for q in d['sides'] if abs(q['c'] - c) < 1]; e = e or [R * np.radians(w)]; sx = np.abs(-34 + (np.arange(M.shape[1]) + .5) * .25); zz = z0 - 18 + (np.arange(M.shape[0]) + .5) * .25; lug = (sx[None] < max(e) + .4) & ((zz > z0 - 1) & (zz < z1 + 1))[:, None] if t == 'lug' else np.zeros_like(f); g = f & ~lug
    b = gaussian_filter(np.where(g, X - np.nanmedian(M), 0), 7) / np.maximum(gaussian_filter(g.astype(float), 7), 1e-3); o[t] = np.where(g, X - np.nanmedian(M) - b, np.nan)
    if t == 'lug': o['e'] = max(e)
    V = []
    for q in (2, 4, 6, 9, 12):
        for sg in (-1, 1):
            j = np.where((sg * (-34 + (np.arange(M.shape[1]) + .5) * .25) > max(e) + q) & (sg * (-34 + (np.arange(M.shape[1]) + .5) * .25) < max(e) + q + 7))[0]; a_ = (zz > z0) & (zz < z1); T = M[a_][:, j]; T = T - np.nanmedian(T); y, x = np.mgrid[:T.shape[0], :T.shape[1]] / 20.; kk = np.isfinite(T); B = np.stack([x**i * y**j_ for i in range(4) for j_ in range(4 - i)], -1); V.append(np.nan if kk.mean() < .7 else K.lines(T - B @ np.linalg.lstsq(B[kk], T[kk], rcond=None)[0]))
    o['V' + t] = V; print(n, li, t, 'lines share at 2,4,6,9,12 mm out (left right):', ' '.join('%.2f' % v for v in V))
o['z'] = (z0, z1); np.savez(out, **o)
