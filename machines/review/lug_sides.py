"""Shape of the handles' sides, from horizontal slices of the mesh. A block swinging round the jar axis leaves side faces that point at the axis: the handle
widens outwards by its own angular width (wedge). A handle squared off with a straight vertical tool has parallel sides (0). A rounded or tapered handle narrows (-).
Per slice and lug: width between the two sides at 25-70 % of the lug's height off the wall; taper = opening angle of the two sides (deg, + = widens outwards);
radial = taper that sides pointing at the axis would give. Median over slices through the middle half of the lug.
usage: lug_sides.py NAME MESH OUT.json [aligned]"""
import sys, json, warnings, numpy as np, trimesh, handle_side as h
warnings.filterwarnings('ignore')
def main(n, mesh, out, al):
    G = np.load(out.replace('_ls.json', '.npy')); L, E = h.lugs(G); L = [q for q in L if q[2] > 4]; m = LOAD(mesh, al); m.apply_scale(25.4 if m.extents[2] < 10 else 1); R = []
    for c, w, _ in L:
        rows = np.where((E[:, h.dist(c) < 6] > 1.5).mean(1) > .6)[0]
        if len(rows) < 8: continue
        a, b = np.percentile(rows, [25, 75]); T = []; cr = np.radians(c)
        for i in np.linspace(a, b, 9):
            sg = trimesh.intersections.mesh_plane(m, [0, 0, 1], [0, 0, m.bounds[0, 2] + (i + .5) * h.DZ])[:, :, :2]
            if len(sg) < 50: continue
            ln = np.linalg.norm(sg[:, 1] - sg[:, 0], axis=1); k_ = np.minimum((ln / .08).astype(int) + 1, 60); id_ = np.repeat(np.arange(len(sg)), k_); t_ = (np.arange(len(id_)) - np.repeat(np.cumsum(k_) - k_, k_) + .5) / k_[id_]; P = sg[id_, 0] + (sg[id_, 1] - sg[id_, 0]) * t_[:, None]; u, v = P @ [np.cos(cr), np.sin(cr)], P @ [-np.sin(cr), np.cos(cr)]; r0 = np.nanmedian(G[int(i)][h.dist(c) > 45]); rr = np.hypot(u, v); near = (np.abs(np.degrees(np.arctan2(v, u))) < w + 12) & (u > 0) & (rr > r0 + .3)
            if near.sum() < 20: continue
            top = np.percentile(rr[near] - r0, 99); W = []
            for f in np.arange(.25, .71, .05):
                x = r0 + f * top; band = near & (np.abs(rr - x) < .06 * top + .08); A, B = v[band & (v > 0)], v[band & (v < 0)]
                if len(A) and len(B): W.append((x, np.max(A) - np.min(B), np.degrees(np.arcsin(np.clip(np.max(A) / x, -1, 1)) - np.arcsin(np.clip(np.min(B) / x, -1, 1)))))
            if len(W) < 5: continue
            W = np.array(W); best = (u, v, rr) if abs(i - (a + b) / 2) <= (b - a) / 15 or not T else best; T.append((2 * np.degrees(np.arctan(np.polyfit(W[:, 0], W[:, 1], 1)[0] / 2)), np.median(W[:, 2]), np.median(W[:, 1]), top))
        if len(T) >= 4: q = np.median(T, 0); R.append(dict(outline=[[round(float(x), 2) for x in q_] for q_ in np.c_[best[0], best[1]][(best[0] > 0) & (np.abs(best[1]) < r0 * .75) & (best[2] > r0 - 2.5)][::4]], r0=float(r0), c=float(c), taper=float(q[0]), radial=float(q[1]), width=float(q[2]), height=float(q[3]), iqr=[float(v) for v in np.percentile(np.array(T)[:, 0], [25, 75])]))
    json.dump(dict(name=n, lugs=R), open(out, 'w'))
def LOAD(src, al):
    if al: return trimesh.load(src, force='mesh')
    from stonevessel.bowl import load, bowl_profiles
    m = load(src); c = m.bounds.mean(0); m.apply_translation([-c[0], -c[1], 0]); return bowl_profiles(m, n_mer=60, refine=2)[3]
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3], len(sys.argv) > 4)
