"""How steady does the pivot have to be? Machine M4 (360-hole plate, guided slide, rotary lap with 20 um grit) with worse and worse pivots, up to M1's wooden peg.
The pivot has two faults: WOBBLE that repeats every turn (2 per turn, peak to peak, um) and random LOOSENESS (sideways play, um).
machines.py fixes the looseness during lapping at 50 um whatever the pivot; here the lap runs on the same loose pivot as the cutting.
Median and range over seeds; oval and out-of-round as in paper 4 section 4. python wooden_peg.py > wooden_peg.txt"""
import sys, os, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import machines as M
lap0 = M.lap
def one(a):
    v, wob, play, grit, strokes, seed = a
    M.lap = lambda s, g, rng=None, peg=0.0: lap0(s, g, strokes=strokes, play=play / 1e3, rng=rng, peg=peg)
    m = M.machine(v, stops=360, index_deg=.1, reach_um=20, play_um=play, peg_oval_um=wob, tmpl_um=50, lap_grit_um=grit, seed=seed); return m['oval'], m['oor'], m['prof']
C = [('worn-in stone pivot (M4)', 'Vase', 30, 50, 20, 6000), ('worn-in stone pivot (M4)', 'Vase-5', 30, 50, 20, 6000),
     ('WOODEN PEG, no lap', 'Vase', 300, 300, 0, 0), ('WOODEN PEG + lap', 'Vase', 300, 300, 20, 6000), ('WOODEN PEG + lap', 'Vase-5', 300, 300, 20, 6000), ('WOODEN PEG + 4x the lapping', 'Vase', 300, 300, 20, 24000)]
C += [('loose only', 'Vase', 30, p, 20, 6000) for p in (100, 200, 300)] + [('loose only, 4x the lapping', 'Vase', 30, 300, 20, 24000)] + [('wobbly only', 'Vase', w, 50, 20, 6000) for w in (40, 50, 75, 100, 150, 300)]
if __name__ == '__main__':
    S = 5; J = [c[1:] + (s,) for c in C for s in range(S)]
    with Pool(4) as p: R = np.array(p.map(one, J, 1)).reshape(len(C), S, 3)
    print(__doc__); print(f"{'pivot':30s} {'vase':7s} {'wobble':>6s} {'loose':>6s} | {'oval':>5s} (range)    | {'out-of-round':>12s} (range)   | profile   (um)")
    for c, r in zip(C, R): m, a, b = np.median(r, 0), r.min(0), r.max(0); print(f"{c[0]:30s} {c[1]:7s} {c[2]:6d} {c[3]:6d} | {m[0]:5.0f} ({a[0]:.0f}-{b[0]:.0f})".ljust(68) + f"| {m[1]:6.0f} ({a[1]:.0f}-{b[1]:.0f})".ljust(24) + f"| {m[2]:5.0f}")
    print('\nTarget (paper 3): oval 11-38 um. Cleanest scans: out-of-round 51-61 um including scan noise.')
