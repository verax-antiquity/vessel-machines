"""Can the disc machine be set by nudging, with no sums? Trace the machine's curve with a PENCIL on the drawing (4:1), no jar needed.
Discs: one-way, each with 3 settings (throw, start, width). Start: discs evenly spaced, throw = rise of the drawing over one spacing (dividers).
'bends' = the same, but the discs start closer together where the drawn line turns, placed by eye.
Nudging: take one setting, move it a step, trace again. If the gaps at 40 places, laid end to end with dividers, add up to less, keep it (and try the same way
again, a longer step); if not, try the other way; else put it back. When a whole round brings nothing, halve the steps. Smallest step 0.1 mm on the board.
Gap reading error 0.1 mm sd on the board (0.025 mm on the jar). The score uses the scan outline; the maker sees only the gaps.
'traces' = pencil lines drawn, every try counted. rms / worst, um on the jar, medians of 6 runs.   python disc_trial.py > disc_trial.txt"""
import json, os, numpy as np
from multiprocessing import Pool
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wholeprofile', 'analyse_%s.json')
def load(n):
    O = np.array(json.load(open(D % n))['ref']); O = O[::-1] if O[0, 1] > O[-1, 1] else O
    O = O[O[:, 1] < -9] if n == 'Vase' else O[(O[:, 1] > O[:, 1].min() + 1) & (O[:, 1] < O[:, 1].max() - .3)]
    return O[np.r_[True, np.diff(np.maximum.accumulate(O[:, 1])) > 0]]
def model(p, n, t):
    a, t0, w = p[1:].reshape(n, 3).T; return p[0] + (0.5 - 0.5 * np.cos(np.pi * np.clip((t[:, None] - t0) / w, 0, 1))) @ a
MARKS = (0, 100, 300, 1000, 3000, 10000)
def run(job):
    nm, n, seed, bend = job; rng = np.random.default_rng(seed); O = load(nm); z, r = O[:, 1], O[:, 0]; h = (z[-1] - z[0]) / (n - 1); c = np.linspace(z[0], z[-1], n)
    R = lambda q: np.interp(q, z, r) + rng.normal(0, .025, np.shape(q))
    lo, hi, st, wd = c - h / 2, c + h / 2, c - h, np.full(n, 2 * h)
    if bend:                                      # more discs where the drawn line turns: equal shares of (turning + length)
        th = np.unwrap(np.arctan2(gaussian_filter1d(np.gradient(r), 3), gaussian_filter1d(np.gradient(z), 3))); g = np.r_[0, np.cumsum(np.abs(np.diff(th)))]; g = g / g[-1] + (z - z[0]) / (z[-1] - z[0])
        e = np.interp(np.linspace(0, 2, n + 1), g, z); lo, hi = e[:-1], e[1:]; m = (lo + hi) / 2; wd = 2 * np.maximum(hi - lo, .5); st = m - wd / 2
    p = np.r_[0, np.c_[R(hi) - R(lo), st, wd].ravel()]; p[0] = R(z[0]) - model(p, n, z[:1])[0]
    # places evenly spaced ALONG the line, so steep and flat parts count alike; the gap is the shortest distance to the line
    s = np.r_[0, np.cumsum(np.hypot(np.diff(r), np.diff(z)))]; q = np.interp(np.linspace(0, s[-1], 40), s, z); dr = np.gradient(r, z); cs = 1 / np.sqrt(1 + np.interp(q, z, dr) ** 2); rq = np.interp(q, z, r)
    see = lambda p: np.abs((model(p, n, q) - rq) * cs + rng.normal(0, .025, 40)).sum()
    zz = np.linspace(z[0], z[-1], 6000)
    def score(p): d = cKDTree(np.c_[model(p, n, zz), zz]).query(O)[0] * 1e3; return np.sqrt((d ** 2).mean()), d.max()
    step = np.r_[1., np.tile([1., 2., 2.], n)]; cut = 0; best = see(p); out = []; mk = list(MARKS)
    def note():
        while mk and cut >= mk[0]: out.append(score(p)); mk.pop(0)
    note()
    while cut < MARKS[-1]:
        s0 = best
        for i in rng.permutation(len(p)):
            for sg in rng.permutation([-1, 1]):
                k = 1.; won = False
                while True:
                    t = p.copy(); t[i] += sg * step[i] * k; cut += 1; note()
                    if i and i % 3 == 0 and t[i] < 1: break
                    v = see(t)
                    if v < best: p, best, won, k = t, v, True, k * 1.6
                    else: break
                if won: break
        cut += 1; best = see(p); note()               # look at the present setting again, so a lucky reading does not stick
        if best > s0 * .99:
            step = step / 2
            if step[1] < .025 / 2: break
            step = np.maximum(step, .025)
    f = score(p)
    while mk: out.append(f); mk.pop(0)
    return [cut, *np.ravel(out)]
if __name__ == '__main__':
    V = ('Vase', 'Vase-1', 'Vase-2r', 'Vase-3r', 'Vase-5'); C = [(12, 0), (24, 0), (12, 1), (24, 1), (36, 1)]
    J = [(v, n, s, b) for n, b in C for v in V for s in range(6)]
    with Pool(4) as P: Z = np.array(P.map(run, J, 1)).reshape(len(C), 5, 6, -1)
    print(__doc__); print('after traces:                 ' + ''.join(f'{m:>12d}' for m in MARKS))
    for (n, b), A in zip(C, Z):
        for v, B in zip(('PV001*', 'Vase-1', 'Vase-2', 'Vase-3', 'Vase-5'), A):
            m = np.median(B, 0); print(f'{n} discs {"bends " if b else "evenly"} {v:8s}       ' + ''.join(f'{m[1+2*i]:6.0f}/{m[2+2*i]:5.0f}' for i in range(len(MARKS))))
    print('* PV001 below its sideways lip.')
