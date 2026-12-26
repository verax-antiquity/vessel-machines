"""Marks of a vertical hand tool beside the handles? Each scan, each side of each handle, on a 0.35 mm map of the outer wall. All in um.
groove : wall 0.6-3.5 mm out from the foot of the handle side against a smooth curve fitted to the wall 5-16 mm out; the lowest 1 mm wide strip. A tool rubbed
         down the handle's side should cut into the wall there: negative. A rounded corner (fillet) left in place is positive.
fifths : the same groove number in five height bands from the bottom to the top of the handle; the drilled hole is usually in the middle one or two.
overrun: the line of the handle's side continued 1.5-7 mm above and below the handle; strip 2 mm wide against the wall 3-9 mm each side of it. Negative = a groove runs on.
lines  : share of the fine relief (0.35-2 mm) that changes ALONG the wall rather than up it: 0.5 no direction, towards 1 vertical lines, towards 0 rings.
         'beside' 2-11 mm from the foot at handle height; 'side' = on the handle's own side face.
Every number has a control: the same measurement at false handle sides on open wall at the same heights (40+ deg from the handles): median and 5-95 % range.
usage: lug_marks.py NAME MESH OUT.json [aligned]"""
import sys, json, warnings, numpy as np, trimesh, handle_side as h, lug_sides as LS
from scipy.ndimage import gaussian_filter
warnings.filterwarnings('ignore'); D = .35
def gmap(s, z, v, S, Z):
    i, j = np.floor((z - Z[0]) / D).astype(int), np.floor((s - S[0]) / D).astype(int); n, m = int((Z[1] - Z[0]) / D), int((S[1] - S[0]) / D); k = (i >= 0) & (i < n) & (j >= 0) & (j < m); q = i[k] * m + j[k]
    c = np.bincount(q, minlength=n * m); return np.where(c > 0, np.bincount(q, v[k], minlength=n * m) / np.maximum(c, 1), np.nan).reshape(n, m)
def lines(M):
    k = np.isfinite(M)
    if k.mean() < .7: return np.nan
    f = lambda g: gaussian_filter(np.where(k, M, 0), g) / np.maximum(gaussian_filter(k.astype(float), g), 1e-6); X = np.where(k, f(.7) - f(4), np.nan); X[np.abs(X) > 5 * np.nanstd(X)] = np.nan; a, b = np.nanmean(np.diff(X, axis=1)**2), np.nanmean(np.diff(X, axis=0)**2); return float(a / (a + b))
def main(n, mesh, out, al):
    G = np.load(out.replace('_lm.json', '.npy')); L, E = h.lugs(G); L = [q for q in L if q[2] > 4]; m = LS.LOAD(mesh, al); m.apply_scale(25.4 if m.extents[2] < 10 else 1); m.apply_translation([0, 0, -m.bounds[0, 2]])
    P, fi = trimesh.sample.sample_surface(m, 5000000, seed=0); N = m.face_normals[fi]; r = np.hypot(P[:, 0], P[:, 1]); o = (N[:, :2] * P[:, :2]).sum(1) / np.maximum(r, 1e-9) > .3; W, wr = P[o], r[o]; th = np.degrees(np.arctan2(W[:, 1], W[:, 0])) % 360; res = []; ctl = dict(groove=[], over=[], lines=[])
    if not L: json.dump(dict(name=n, sides=[], ctl=ctl), open(out, 'w')); return
    far = lambda a: min(h.dist(c)[int(a) % 360] for c, _, _ in L)
    def wall(e, sg, z0, z1, R):          # map of radius: s = mm outwards from the line e, going away from the handle
        d = (th - e + 180) % 360 - 180; s = sg * np.radians(d) * R; k = (np.abs(s) < 18) & (W[:, 2] > z0 - 9) & (W[:, 2] < z1 + 9); return gmap(s[k], W[k, 2], wr[k] * 1e3, (-10, 17), (z0 - 8, z1 + 8))
    sx = -10 + (np.arange(int(27 / D)) + .5) * D
    def prof(M, a, b, fit, ev):
        q = M[a:b]
        if len(q) < 4 or np.isfinite(q[:, fit | ev]).mean() < .6: return None
        q = q - np.nanmedian(q[:, fit], 1)[:, None]; p = np.nanmedian(q, 0); k = fit & np.isfinite(p); c = np.polyfit(sx[k], p[k], 2); return p - np.polyval(c, sx)
    def measure(e, sg, z0, z1, R):
        M = wall(e, sg, z0, z1, R); a, b = int(8 / D), M.shape[0] - int(8 / D); o = {}; q = b - a; p = prof(M, a + q // 5, b - q // 5, (sx > 5) & (sx < 16), (sx > .5) & (sx < 3.6))
        if p is not None: w = [np.nanmean(p[(sx >= t) & (sx < t + 1.05)]) for t in np.arange(.6, 2.6, .35)]; o['groove'] = float(np.min(w))
        o['fifths'] = []
        for t5 in range(5):
            p5 = prof(M, a + t5 * q // 5, a + (t5 + 1) * q // 5, (sx > 5) & (sx < 16), (sx > .5) & (sx < 3.6)); w = None if p5 is None else [np.nanmean(p5[(sx >= t) & (sx < t + 1.05)]) for t in np.arange(.6, 2.6, .35)]; o['fifths'].append(None if w is None else float(np.min(w)))
        V = []
        for u, v in ((a - int(7 / D), a - int(1.5 / D)), (b + int(1.5 / D), b + int(7 / D))): p = prof(M, u, v, (np.abs(sx) > 3) & (np.abs(sx) < 9), np.abs(sx) < 1.2); V.append(None if p is None else float(np.nanmean(p[np.abs(sx) < 1.05])))
        o['over'] = V; T = M[a:b, (sx > 2) & (sx < 11)]; T = T - np.nanmedian(T); y, x = np.mgrid[:T.shape[0], :T.shape[1]] / 20.; k = np.isfinite(T); B = np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1)
        if k.mean() > .7: o['lines'] = lines(T - B @ np.linalg.lstsq(B[k], T[k], rcond=None)[0])
        return o
    for c, w, _ in L:
        rows = np.where((E[:, h.dist(c) < 6] > 1.5).mean(1) > .6)[0]
        if len(rows) < 10: continue
        z0, z1 = rows[0] * h.DZ, (rows[-1] + 1) * h.DZ; R = float(np.nanmedian(G[rows][:, h.dist(c) > 45]))
        kz = (W[:, 2] > z0 + .25 * (z1 - z0)) & (W[:, 2] < z1 - .25 * (z1 - z0)); d = (th - c + 180) % 360 - 180; Pz = P[(P[:, 2] > z0 + 1) & (P[:, 2] < z1 - 1)]; Nz = N[(P[:, 2] > z0 + 1) & (P[:, 2] < z1 - 1)]
        for sg in (-1, 1):
            b = np.arange(0, 60, .25); e_ = sg * d[kz]; rr = wr[kz]; f = np.array([np.median(rr[(e_ >= t) & (e_ < t + .25)]) if ((e_ >= t) & (e_ < t + .25)).sum() > 8 else np.nan for t in b]); i = np.where((f - R < .5))[0]; i = i[b[i] > 4]
            if not len(i): continue
            e = (c + sg * b[i[0]]) % 360; o = measure(e, sg, z0, z1, R); cr = np.radians(c); u, v = Pz[:, :2] @ [np.cos(cr), np.sin(cr)], sg * (Pz[:, :2] @ [-np.sin(cr), np.cos(cr)]); nv = sg * (Nz[:, :2] @ [-np.sin(cr), np.cos(cr)]); hw = R * np.sin(np.radians(b[i[0]])); k = (nv > .85) & (np.abs(v - hw) < 4) & (u > R * .9) & (np.hypot(u, v) > R + .8)
            if k.sum() > 2000:
                M = gmap(u[k], Pz[k, 2], v[k] * 1e3, (np.percentile(u[k], 5), np.percentile(u[k], 95)), (z0 + 1, z1 - 1)); y, x = np.mgrid[:M.shape[0], :M.shape[1]] / 20.; kk = np.isfinite(M); B = np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1); T = M - B @ np.linalg.lstsq(B[kk], M[kk], rcond=None)[0]; T[np.abs(T) > 400] = np.nan; o['side'] = lines(T)
            o.update(c=float(c), sg=sg, edge=float(b[i[0]])); res.append(o)
        if len(ctl['groove']) < 40:
            for a in np.arange(0, 360, 9):
                if far(a) > 42 and min(far(a + 18), far(a - 18)) > 30:
                    for sg in (-1, 1): q = measure(a, sg, z0, z1, R); ctl['groove'] += [q['groove']] if 'groove' in q else []; ctl['over'] += [t for t in q['over'] if t is not None]; ctl['lines'] += [q['lines']] if 'lines' in q else []
    json.dump(dict(name=n, sides=res, ctl=ctl), open(out, 'w'))
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3], len(sys.argv) > 4)
