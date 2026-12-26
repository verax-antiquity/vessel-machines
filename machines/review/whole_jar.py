"""Outline and roundness together, with drifting (correlated) errors: one simulated whole jar body, no handles.
Outline: the corrected strip of strip_corrected.py (4:1 board; pegs, blocks and drawn line each +-0.1 mm on the board).
Roundness: the M4 errors of ../machines.py (index 0.1 deg, reach 20 um, pivot play 50 um, pivot oval 30 um, lap 20 um grit).
drift 0  = errors independent at every one of the 360 stops. drift 30 / 120 = they wander smoothly over about that many degrees (same sd).
wear     = the tool also shortens steadily during the job by this much, um (from the first stop to the last, so it leaves a step at the join).
Each slice is on its own row; reach and wear act on radius. Outline error is square to the wall, against the scan, after one sideways re-set of the tool (same at all heights).
Errors act on radius the same way at every height, so roundness hardly depends on the vase.
Medians of 9 runs, um.   python whole_jar.py > whole_jar.txt"""
import sys, os, numpy as np
from multiprocessing import Pool
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + '/..']
from strip_corrected import build, V
from machines import lap, NT, th
def body(nm, seed, strip):
    _, r, C, O = build(nm, 4, 5, .3, .1, .1, seed, keep=True); C = C if strip else O
    z0, z1 = np.percentile(O[:, 1], [4, 96]); z = np.linspace(z0, z1, 120)
    def rz(P):                                    # outermost crossing at each height
        out = np.full(len(z), np.nan)
        for i, h in enumerate(z):
            j = np.flatnonzero((P[:-1, 1] - h) * (P[1:, 1] - h) <= 0)
            if len(j): t = (h - P[j, 1]) / np.where(P[j + 1, 1] == P[j, 1], 1, P[j + 1, 1] - P[j, 1]); out[i] = (P[j, 0] + t * (P[j + 1, 0] - P[j, 0])).max()
        return out
    a = rz(C); ok = np.isfinite(a); return z[ok], a[ok], O
def run(a):
    nm, strip, drift, wear, seed = a; rng = np.random.default_rng(100 + seed); z, R, O = body(nm, seed, strip); N = 360
    def err(sd):
        x = rng.normal(size=N)
        if drift: x = gaussian_filter1d(rng.normal(size=N * 3), drift / 2.5)[N:2 * N]; x = x / SD[drift]
        return x * sd
    reach = err(.020); px, py = err(.050 / 2), err(.050 / 2); idx = np.radians(err(.1)); surf = np.full((NT, len(z)), 1e9); half = np.arcsin(min(10 / R.max(), 1))
    for k in range(N):
        phi = 2 * np.pi * k / N + idx[k]; d = np.abs((th - phi + np.pi) % (2 * np.pi) - np.pi); f = d <= half
        rr = R - .015 * np.cos(2 * phi) - px[k] + reach[k] + wear / 1e3 * k / N
        surf[f] = np.minimum(surf[f], rr[None] / np.cos(d[f])[:, None])
    surf = lap(surf, .020, rng=rng, peg=.030)
    X = np.c_[np.ones(NT), np.cos(th), np.sin(th), np.cos(2 * th), np.sin(2 * th)]; c = np.linalg.lstsq(X, surf, rcond=None)[0]
    P = np.c_[c[0], z]; g = np.gradient(P, axis=0); n = np.c_[g[:, 1], -g[:, 0]] / np.hypot(*g.T)[:, None]; s_ = np.r_[0, np.cumsum(np.hypot(*np.diff(O, axis=0).T))]; u_ = np.linspace(0, s_[-1], 20000); O = np.c_[np.interp(u_, s_, O[:, 0]), np.interp(u_, s_, O[:, 1])]; T = cKDTree(O); i = T.query(P)[1]; e = ((P - O[i]) * n).sum(1) * 1e3
    for _ in range(5):                            # one re-set of the tool's reach (sideways, same at all heights), found by a test cut
        P = P - np.c_[np.full(len(z), (e * n[:, 0]).sum() / (n[:, 0] ** 2).sum() / 1e3), np.zeros(len(z))]; i = T.query(P)[1]; e = ((P - O[i]) * n).sum(1) * 1e3
    return np.median(2 * np.hypot(c[3], c[4])) * 1e3, np.median(np.ptp(surf - X[:, :3] @ c[:3], 0)) * 1e3, np.sqrt((e ** 2).mean()), np.abs(e).max()
SD = {d: gaussian_filter1d(np.random.default_rng(1).normal(size=400000), d / 2.5).std() for d in (30, 120)}
if __name__ == '__main__':
    CASES = [('exact outline, independent errors', 0, 0, 0), ('strip outline, independent errors', 1, 0, 0), ('strip outline, drift 30 deg', 1, 30, 0), ('strip outline, drift 120 deg', 1, 120, 0), ('strip outline, drift 30, wear 50', 1, 30, 50)]
    J = [(v, s, d, w, k) for _, s, d, w in CASES for v in V for k in range(9)]
    for v in V:                                   # control: the exact outline must score about zero before any machine error
        z, R, O = body(v, 0, 0); d = cKDTree(O).query(np.c_[R, z])[0]; g = np.hypot(*np.diff(O, axis=0).T).mean() / 2; assert d.max() < g * 1.1, (v, d.max())
    with Pool(4) as p: Z = np.array(p.map(run, J, 1)).reshape(len(CASES), len(V), 9, 4)
    print(__doc__); print('oval / out-of-round / outline rms / outline worst')
    for c, z in zip(CASES, Z):
        print(c[0])
        for v, q in zip(V, z): m = np.median(q, 0); print(f'  {v:8s} {m[0]:4.0f} /{m[1]:4.0f} /{m[2]:4.0f} /{m[3]:4.0f}')
