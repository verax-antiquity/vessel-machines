"""How round is the wall between the handles, at handle height, against the wall just above and below?
No tool that makes full turns against the vessel can reach the band at handle height, so if the body was turned or lapped in full turns the
band had to be done another way. Uses the grids saved by handle_side.py (1 degree x 0.5 mm, chips kept out by medians).
The centre is a straight line fitted through the slices outside the band, so the handles cannot pull it. In each row the mean of the
wall is removed. band  = mean shape over the handle heights, wall only (3 mm clear of each handle and its fillet);
rest = the same for windows of the same height and the SAME angles outside the band (median of the windows).
Spread = 2nd to 98th percentile of the wall's radius round the vessel (um). side = radius in the first 12 degrees beside the handles minus the
wall 60-90 degrees from them (um, + = proud)."""
import sys, json, glob, os, warnings, numpy as np
import handle_side as h
from scipy.ndimage import median_filter, label
warnings.filterwarnings('ignore'); D = __import__('stonevessel.paths', fromlist=['WORK']).WORK + '/hs/'
def band(n):
    G = np.load(D + n + '.npy'); L, E = h.lugs(G)
    L = [q for q in L if q[2] > 4]
    if len(L) != 2 or not 150 < abs(L[0][0] - L[1][0]) < 210: return None
    ht = np.zeros(len(G)); near = np.min([h.dist(c) for c, _, _ in L], 0)
    for c, w, _ in L: ht = np.maximum(ht, (E[:, h.dist(c) < w] > .4).mean(1))
    ok = np.isfinite(G).sum(1) > 300; core = np.max([(E[:, h.dist(c) < 6] > 2).mean(1) for c, _, _ in L], 0) > .5
    if core.sum() < 8: return None
    b0, b1 = np.where(core)[0][[0, -1]]; m = int(4 / h.DZ); out = ok.copy(); out[max(0, b0 - m):b1 + m + 1] = False; rows = np.where(out)[0]; rows = rows[(rows > np.where(ok)[0][0] + 10) & (rows < np.where(ok)[0][-1] - 10)]
    C = []
    for i in rows:
        k = np.isfinite(G[i]) & (np.abs(G[i] - np.nanmedian(G[i])) < 1.5); c = h.fit(G[i], k, h.C2) if k.sum() > 200 else None
        if c is not None: C.append((i, c[1], c[2]))
    C = np.array(C)
    if len(C) < 30: return None
    def line(y):
        k = np.ones(len(C), bool)
        for _ in range(8): p = np.polyfit(C[k, 0], y[k], 1); e = y - np.polyval(p, C[:, 0]); k = np.abs(e) < 3 * 1.48 * np.median(np.abs(e)) + .005
        return p
    px, py = line(C[:, 1]), line(C[:, 2]); I = np.arange(len(G)); R = G - np.outer(np.polyval(px, I), np.cos(h.A)) - np.outer(np.polyval(py, I), np.sin(h.A)); R -= np.nanmedian(np.where(near >= 55, R, np.nan), 1)[:, None]
    H = b1 - b0 - 2; sm = lambda a, b: np.nanmedian(R[a:b], 0)
    if H < 6: return None
    p = sm(b0 + 1, b1); wall = np.ones(360, bool); edges = []
    for c, w, _ in L:                                            # walk out from each handle until the wall is reached
        for sg in (-1, 1):
            q = int(w * .5)
            while q < 60 and not (abs(p[int(c + sg * q) % 360]) < .25 or (p[int(c + sg * q) % 360] <= p[int(c + sg * (q + 1)) % 360] and p[int(c + sg * q) % 360] < .6)): q += 1
            q += int(np.degrees(3 / np.nanmedian(G[b0:b1]))) + 1; edges.append((c, sg, q))
        d = (np.arange(360) + .5 - c + 180) % 360 - 180; wall &= ~((d > -edges[-2][2]) & (d < edges[-1][2]))
    if wall.sum() < 150: return None
    def spread(p):
        x = p[wall]; x = x[np.isfinite(x)]; return np.ptp(np.percentile(x, [2, 98])) * 1e3 if len(x) > .85 * wall.sum() else np.nan
    def side(p): return (np.nanmean([np.nanmean([p[int(c + sg * (q + t)) % 360] for t in range(12)]) for c, sg, q in edges]) - np.nanmean(p[near >= 60])) * 1e3
    W = [sm(a, a + H) for a in range(rows[0], rows[-1] - H, max(2, H // 2)) if out[a:a + H].all() and a > rows[0]]
    if len(W) < 2: return None
    rs = [spread(q) for q in W]
    return dict(name=n, r=float(np.nanmedian(G)), h=(b1 - b0) * h.DZ, wall=int(wall.sum()), band=spread(p), rest=float(np.nanmedian(rs)), worst=float(np.nanmax(rs)), side=side(p), side_rest=float(np.nanmedian([side(q) for q in W])), n=len(W), prof=np.where(wall, p, np.nan).tolist(), rest_prof=np.where(wall, np.nanmedian(W, 0), np.nan).tolist())
def group(n): return 'UnchartedX' if n.lower().startswith('vase') else 'Petrie' if n.startswith('UC') else 'Manchester' if n.startswith('MAN') else 'modern (MR)' if n.startswith('MR') else 'synthetic' if n.startswith('SYN') else 'other'
if __name__ == '__main__':
    rows = [r for r in (band(os.path.basename(f)[:-4]) for f in sorted(glob.glob(D + '*.npy'))) if r]; rows.sort(key=lambda r: (group(r['name']), r['name']))
    T = [__doc__, '', f"{'group':12s} {'scan':22s}{'R mm':>5s}{'band mm':>8s}{'wall deg':>9s} | {'spread band':>11s}{'rest':>6s}{'worst':>7s}{'ratio':>7s} | {'side band':>9s}{'rest':>6s}"]
    for r in rows: T.append(f"{group(r['name']):12s} {r['name']:22s}{r['r']:5.0f}{r['h']:8.1f}{r['wall']:9d} | {r['band']:11.0f}{r['rest']:6.0f}{r['worst']:7.0f}{r['band'] / r['rest']:7.1f} | {r['side']:9.0f}{r['side_rest']:6.0f}")
    open(os.path.dirname(os.path.abspath(__file__)) + '/handle_band.txt', 'w').write('\n'.join(T) + '\n'); json.dump(rows, open(D + 'band.json.tmp', 'w')); print('\n'.join(T[2:]))
