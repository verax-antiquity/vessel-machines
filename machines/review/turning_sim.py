"""Continuous turning instead of indexed vertical passes, with the same pivot, tool-reach and template errors as machines.py M1-M4.
The jar turns steadily; a tool held by the same guide and template takes one full turn at each height (so each height is cut on a different turn).
Errors within a turn: pivot wobble that repeats every turn (2 per turn), random sideways looseness, random tool reach. In indexed work the last two are
redrawn at every stop. Here they drift smoothly round the turn; 'drift' is the angle over which they change (30, 90 deg), an assumption.
'passes' = finishing turns at the same setting (each removes only what stands proud). Lap = the M4 lap, 20 um grit.
Tool force, chatter and whether a tool could cut hard stone this way are NOT modelled. Median (range) over 9 runs, um.   python turning_sim.py > turning_sim.txt"""
import sys, os, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import machines as M
NT, th = M.NT, M.th; K = np.fft.rfftfreq(NT, 1 / NT)
def drift(rng, n, deg):
    "n smooth periodic random curves round the turn, unit rms"
    f = np.fft.rfft(rng.normal(size=(NT, n)), axis=0) * np.exp(-.5 * (K * np.radians(deg) / 2) ** 2)[:, None]
    g = np.fft.irfft(f, NT, axis=0); return g / np.sqrt((g ** 2).mean())
def turn(v, reach, play, peg, tmpl, passes, deg, grit, seed):
    rng = np.random.default_rng(seed); z, R = M.target(v); n = len(z)
    t = R + tmpl / 1e3 * np.interp(z, np.linspace(z[0], z[-1], 6), rng.normal(0, 1, 6)); s = np.full((NT, n), 1e9)
    for _ in range(passes):
        # looseness: uniform inside a circle of radius `play`, so rms 1/2 of it along the tool direction, as in machines.py
        s = np.minimum(s, t - peg / 2e3 * np.cos(2 * th)[:, None] + play / 2e3 * drift(rng, n, deg) + reach / 1e3 * drift(rng, n, deg))
    if grit: s = M.lap(s, grit / 1e3, rng=rng, peg=peg / 1e3)
    X = np.c_[np.ones(NT), np.cos(th), np.sin(th), np.cos(2 * th), np.sin(2 * th)]; c = np.linalg.lstsq(X, s, rcond=None)[0]
    p = np.median(s, 0) - R; return np.median(2 * np.hypot(c[3], c[4])) * 1e3, np.median(np.ptp(s - X[:, :3] @ c[:3], 0)) * 1e3, np.std(p) * 1e3
# reach, play, wobble, template: M1, M2, M3 values
E = {'wooden peg, hand template (M1 errors)': (150, 300, 300, 200), 'stone pivot, template on guide (M2 errors)': (60, 100, 150, 100), 'round pivot, guided slide (M3 errors)': (20, 50, 30, 50)}
C = [(k, e, p, d, 0) for k, e in E.items() for p in (1, 10) for d in (30, 90)] + [(k, e, 10, 30, 20) for k, e in E.items()]
def one(a): return turn('Vase', *a)
if __name__ == '__main__':
    J = [(*e, p, d, g, s) for _, e, p, d, g in C for s in range(9)]
    with Pool(4) as P: Q = np.array(P.map(one, J, 1)).reshape(len(C), 9, 3)
    print(__doc__); print(f"{'errors':44s} {'passes':>6s} {'drift':>5s} {'lap':>4s} | {'oval':>16s} | {'out-of-round':>16s} | {'profile':>14s}")
    f = lambda q, i: f'{np.median(q[:, i]):.0f} ({q[:, i].min():.0f}-{q[:, i].max():.0f})'
    for (k, e, p, d, g), q in zip(C, Q): print(f"{k:44s} {p:6d} {d:5d} {'yes' if g else 'no':>4s} | {f(q,0):>16s} | {f(q,1):>16s} | {f(q,2):>14s}")
    print('\nIndexed machines, same errors, no lap (paper 4 section 4): M1 oval 364, out-of-round 1058; M2 149, 378; M3 36, 130. With lap: M4 27, 37.')
