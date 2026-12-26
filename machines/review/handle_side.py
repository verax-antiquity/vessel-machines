"""Is the wall beside and in line with the handles less true than the wall between them?
A lap carved to the outline and rocked between the handles (lap_handles.py) never reaches the strip of wall in line with a handle.
Outer-wall vertices are averaged on a grid of 1 degree x 0.5 mm in the vessel's own axis frame. Zones:
  line   within the handle's width in angle, above and below it, at least 4 mm clear of it
  beside 2 mm clear of the handle's edge out to 12 degrees further, at the handle's heights
  open   60-90 degrees from the handles, compared at the same heights as each of the other two
Level = mean radius minus the circle fitted to the open wall at that height (um; + = stands proud).
Rough = rms left after a smooth (quadratic) patch 12 degrees x 10 mm is removed (um); ratio = zone / open wall.
usage: handle_side.py NAME MESH OUT.json [aligned]"""
import sys, json, warnings, numpy as np, trimesh
warnings.filterwarnings('ignore')
DZ = .5
def grid(m):
    v, n = m.vertices, m.vertex_normals; r = np.hypot(v[:, 0], v[:, 1]); out = (n[:, 0] * v[:, 0] + n[:, 1] * v[:, 1]) / np.maximum(r, 1e-9) > .35
    v, r = v[out], r[out]; z0 = v[:, 2].min(); i = ((v[:, 2] - z0) / DZ).astype(int); j = (np.degrees(np.arctan2(v[:, 1], v[:, 0])) % 360).astype(int) % 360; k = i * 360 + j; N = (i.max() + 1) * 360
    c = np.bincount(k, minlength=N); s = np.bincount(k, r, minlength=N); return np.where(c > 0, s / np.maximum(c, 1), np.nan).reshape(-1, 360)
A = np.radians(np.arange(360) + .5); C1 = np.c_[np.ones(360), np.cos(A), np.sin(A)]; C2 = np.c_[C1, np.cos(2 * A), np.sin(2 * A)]
def fit(r, k, B):
    for _ in range(6):
        if k.sum() < 60: return None
        c = np.linalg.lstsq(B[k], r[k], rcond=None)[0]; e = r - B @ c; s = 1.48 * np.nanmedian(np.abs(e[k])) + .02; k2 = np.isfinite(r) & (np.abs(e) < 3.5 * s)
        if (k2 == k).all(): break
        k = k2
    return c
def dist(c): d = np.abs(np.arange(360) + .5 - c) % 360; return np.minimum(d, 360 - d)
def lugs(G):
    E = np.full_like(G, np.nan)
    for i, r in enumerate(G):
        k = np.isfinite(r)
        if k.sum() < 200: continue
        k &= np.abs(r - np.nanmedian(r)) < 1.5; c = fit(r, k, C2)
        if c is not None: E[i] = r - C2 @ c
    big = (E > 2).sum(0) * DZ; big = np.convolve(np.r_[big[-3:], big, big[:3]], np.ones(7) / 7, 'valid'); L = []
    on = big > 1.5
    if on.all() or not on.any(): return [], E
    s = np.where(~on)[0][0]; idx = (np.arange(360) + s) % 360; run = []
    for a in list(idx) + [None]:
        if a is not None and on[a]: run.append(a); continue
        if run:
            x = np.unwrap(np.radians(np.array(run) + .5)); w = big[run]; c = np.degrees((x * w).sum() / w.sum()) % 360
            if 4 <= len(run) <= 80: L.append((c, len(run) / 2, w.max()))
        run = []
    return L, E
def rough(R):
    y, x = np.mgrid[:R.shape[0], :R.shape[1]]; k = np.isfinite(R)
    if k.mean() < .7: return np.nan
    x = x / R.shape[1] - .5; y = y / R.shape[0] - .5; B = np.c_[np.ones(k.sum()), x[k], y[k], x[k] * y[k], x[k]**2, y[k]**2]
    e = R[k] - B @ np.linalg.lstsq(B, R[k], rcond=None)[0]
    e = e[np.abs(e - np.median(e)) < 5 * 1.48 * np.median(np.abs(e - np.median(e))) + 1e-6]; return e.std() * 1e3          # single chips dropped
def analyse(G):
    L, E = lugs(G); H = len(G)
    if not L: return dict(lugs=0)
    near = np.min([dist(c) for c, _, _ in L], 0); hit = np.zeros_like(G, bool)
    for c, w, _ in L: hit |= (E > .25) & (dist(c) < w + 14)[None, :]
    rows = np.where(np.isfinite(G).sum(1) > 250)[0]; lo, hi = rows[0] + int(5 / DZ), rows[-1] - int(5 / DZ); D = np.full_like(G, np.nan); op = near >= 55
    for i in range(lo, hi):
        k = op & np.isfinite(G[i]); c = fit(G[i], k, C1) if k.sum() > 60 else None
        if c is not None: D[i] = np.where(np.abs(G[i] - C1 @ c) < 3, G[i] - C1 @ c, np.nan)
    n = int(10 / DZ); out = {'line': [], 'beside': []}; S = 12
    opens = [[(a + q) % 360 for q in range(S)] for a in range(0, 360, 6) if near[[(a + q) % 360 for q in range(S)]].min() >= 60]
    for i in range(lo, hi - n, n // 2):
        sl = slice(i, i + n); o = [rough(D[sl][:, a]) for a in opens]; o = [q for q in o if np.isfinite(q)]
        if len(o) < 3: continue
        lv0 = np.nanmean([np.nanmean(D[sl][:, a]) for a in opens])
        for c, w, _ in L:
            col = [int(c - S / 2 + q) % 360 for q in range(S)]; pad = slice(max(0, i - int(4 / DZ)), i + n + int(4 / DZ)); wide = [int(c - w + q) % 360 for q in range(int(2 * w) + 1)]
            if hit[pad][:, wide].mean() < .02: out['line'].append((i * DZ, np.nanmean(D[sl][:, col]) * 1e3, rough(D[sl][:, col]), np.median(o), lv0 * 1e3))
            h = hit[sl][:, wide]
            if h.any(1).mean() > .8:
                for sg in (-1, 1):
                    ed = 0
                    for q in range(0, int(w) + 14):
                        if hit[sl][:, int(c + sg * q) % 360].mean() > .1: ed = q
                    st = ed + int(np.degrees(2 / np.nanmedian(G[sl]))) + 1; cc = [int(c + sg * (st + q)) % 360 for q in range(S)]; out['beside'].append((i * DZ, np.nanmean(D[sl][:, cc]) * 1e3, rough(D[sl][:, cc]), np.median(o), lv0 * 1e3))
    r = dict(lugs=len(L), centres=[round(float(c)) for c, _, _ in L], widths=[float(2 * w) for _, w, _ in L], height=H * DZ, radius=float(np.nanmedian(G)))
    for z, v in out.items():
        v = np.array(v, float).reshape(-1, 5); v = v[np.isfinite(v).all(1)]; r[z] = dict(n=len(v), level=float(np.median(v[:, 1] - v[:, 4])), rough=float(np.median(v[:, 2])), open=float(np.median(v[:, 3])), ratio=float(np.exp(np.median(np.log(v[:, 2] / v[:, 3]))))) if len(v) >= 2 else dict(n=len(v))
    return r
if __name__ == '__main__':
    n, src, out = sys.argv[1:4]
    if len(sys.argv) > 4: m = trimesh.load(src, force='mesh')
    else:
        from stonevessel.bowl import load, bowl_profiles
        m = load(src); c = m.bounds.mean(0); m.apply_translation([-c[0], -c[1], 0]); m = bowl_profiles(m, n_mer=60, refine=2)[3]
    G = grid(m); np.save(out.replace('.json', '.npy'), G); r = analyse(G); r['name'] = n; json.dump(r, open(out, 'w')); print(json.dumps(r))
