"""Closing the loop on the strip and blocks: correct the BOARD, not the stone.
On the board the strip can be compared with the drawn line. Wherever the gap can be seen, the maker adds a peg there (strip) or splits
the corner block in two (block), and looks again. Nothing is calculated and nothing is compared with the scan until the end.
gap seen    = smallest gap between strip and line that the maker notices ON THE BOARD (0.3 mm; by eye or a feeler)
line wander = the drawn line itself is wrong: smooth error, sd on the board, varying over ~20 mm of board (hand drawing). The maker cannot see this.
setting     = every peg and block is set off the line by this sd on the board, independently, and re-set never.
Strip = smooth curve through the pegs, meeting each block along the line's direction (as batten_blocks.py). Limits: pegs no closer than 6 mm on the board, blocks not shorter than 2 mm.
'bend' = share of the strip bent tighter than its limit Rmin (the strip would then stand off the pegs, so the fit is optimistic there).
rms / worst point against the scan, um on the jar; median of 9 builds.   python strip_corrected.py > strip_corrected.txt"""
import os, sys, numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
H = os.path.dirname(os.path.abspath(__file__)); ns = {}; exec(open(H + '/../batten/batten_blocks.py').read().split("L=['Batten")[0], ns); load, arcfit = ns['load'], ns['arcfit']
def build(nm, ratio, Rmin, see, wander, setting, seed, rounds=40, keep=False):
    rng = np.random.default_rng(seed); O = load(nm); s = np.r_[0, np.cumsum(np.hypot(*np.diff(O, axis=0).T))]; S = np.linspace(0, s[-1], int(s[-1] / .05)); ds = S[1]
    Q0 = np.c_[np.interp(S, s, O[:, 0]), np.interp(S, s, O[:, 1])]; g = np.gradient(Q0, axis=0); n = np.c_[-g[:, 1], g[:, 0]] / np.hypot(*g.T)[:, None]
    w = gaussian_filter1d(rng.normal(size=len(S) + 4000), 20 / ratio / ds / 2)[2000:-2000]; w *= wander / ratio / w.std() if wander else 0
    Q = Q0 + n * w[:, None]; g = np.gradient(Q, axis=0); th = np.unwrap(np.arctan2(g[:, 1], g[:, 0])); k = np.abs(np.gradient(gaussian_filter1d(th, 10), S))
    t = k > 1 / Rmin; idx = np.flatnonzero(np.diff(np.r_[0, t.astype(int), 0])); B = [[max(a - 6, 0), min(b + 6, len(S))] for a, b in zip(idx[::2], idx[1::2]) if b - a > 2]
    M = []                                                            # merge overlapping blocks
    for a, b in B:
        if M and a <= M[-1][1]: M[-1][1] = b
        else: M.append([a, b])
    B = M; used = np.zeros(len(S), bool)
    for a, b in B: used[a:b] = True
    e = np.flatnonzero(np.diff(np.r_[0, (~used).astype(int), 0])); P = []
    for a, b in zip(e[::2], e[1::2]): m = max(int((S[b - 1] - S[a]) / 4), 1) if b - a > 2 else 1; P.append(sorted(set(np.linspace(a, b - 1, m + 1).astype(int))))
    off = {}; o = lambda key: off.setdefault(key, rng.normal(0, setting / ratio) if setting else 0.0)
    gd = min(6 / ratio, 3.0); first = None
    for it in range(rounds):
        C = np.empty_like(Q); own = np.empty(len(S), int); bend = []
        for j, (a, b) in enumerate(B): c, R = arcfit(Q[a:b]); v = Q[a:b] - c; C[a:b] = c + v / np.hypot(*v.T)[:, None] * R + n[a:b] * o(('b', a)); own[a:b] = -j - 1
        for j, p in enumerate(P):
            a, b = p[0], p[-1] + 1; own[a:b] = j
            if len(p) < 2 or b - a < 3: C[a:b] = Q[a:b]; continue
            y = Q[p] + n[p] * np.array([o(('p', i)) for i in p])[:, None]; u = g / np.hypot(*g.T)[:, None]
            cs = CubicSpline(S[p], y, bc_type=((1, u[p[0]]), (1, u[p[-1]]))); C[a:b] = cs(S[a:b]); d1, d2 = cs(S[a:b], 1), cs(S[a:b], 2); bend.append(np.abs(d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]) / np.hypot(*d1.T) ** 3 > 1.15 / Rmin)
        gap = np.abs(((C - Q) * n).sum(1)); d = cKDTree(C).query(O)[0] * 1e3; r = (np.sqrt((d ** 2).mean()), d.max(), len(B), sum(map(len, P)), 100 * np.concatenate(bend).mean())
        if first is None: first = r
        done = True
        for i in np.argsort(-gap):
            if gap[i] < see / ratio: break
            j = own[i]
            if j < 0:
                a, b = B[-j - 1]; m = int(np.clip(i, a + (b - a) // 4, b - (b - a) // 4))
                if (b - a) * ds * ratio < 4: continue
                B[-j - 1:-j] = [[a, m], [m, b]]; done = False; break
            q = P[j]
            if min(abs(S[i] - S[x]) for x in q) < gd / 2: continue
            P[j] = sorted(q + [int(i)]); done = False; break
        if done: break
    return (first, r, C, O) if keep else (first, r)
V = ('Vase', 'Vase-1', 'Vase-2r', 'Vase-3r', 'Vase-5')
def one(a): return build(*a)
if __name__ == '__main__':
    K = [('4:1 board', 4, 5), ('full size, 0.24 mm wood strip', 1, 15)]; E = [('exact line and pegs', 0, 0), ('pegs/blocks +-0.1, line +-0.1 mm', .1, .1), ('pegs/blocks +-0.1, line +-0.3 mm', .3, .1)]
    J = [(v, r, R, .3 if r == 4 else .1, w, s, k) for _, r, R in K for _, w, s in E for v in V for k in range(9 if w else 1)]
    with Pool(4) as p: Z = p.map(one, J, 1)
    print(__doc__); print('Full size: gap seen 0.1 mm (feeler), errors below are on the full-size drawing, so they reach the jar undivided.\n'); it = iter(Z)
    for kn, r, R in K:
        for en, w, s in E:
            print(f'{kn} | {en}')
            for v in V:
                q = np.array([next(it) for _ in range(9 if w else 1)]); f, l = np.median(q[:, 0], 0), np.median(q[:, 1], 0)
                print(f'  {v:8s} first try {f[0]:4.0f} /{f[1]:4.0f}, {f[2]:.0f} blocks {f[3]:.0f} pegs | corrected {l[0]:4.0f} /{l[1]:4.0f}, {l[2]:.0f} blocks {l[3]:.0f} pegs, bend {l[4]:.0f}%')
