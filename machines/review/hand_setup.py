"""Review test 2: can the disc and arc-knob settings be found by hand from a drawing, with no fitting?
Drawing: the outline drawn at 4x; radii read with a ruler to +-0.2 mm on the drawing (+-0.05 mm on the jar).
DISCS, hand rule: discs every h mm of height, each a raised-cosine step over 2h (they overlap by half).
  Each disc's whole throw is spread over 2h and the discs overlap by half, so the rises add up correctly if
  throw = rise of the outline over one spacing h, read off the drawing centred on that disc. No arithmetic
  beyond reading two radii and taking the difference; the base radius is set to the drawing at the foot.
  Optional trial cut: cut, measure the jar radius at each node, and correct each disc by the same rule
  applied to the error (one round).
ARC KNOBS, compass rule: split the outline into n equal lengths; for each piece pick three points
  (ends and middle) off the drawing and find the circle through them with two perpendicular bisectors
  (classic compass construction); pivot = centre, arm = radius. Tool follows each arc over its piece.
Scored against the scan outline: rms and max nearest distance, um. Compared with the computer fits."""
import json, numpy as np
from scipy.spatial import cKDTree
import os; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
def load(n):
    O = np.array(json.load(open(f'{D}/wholeprofile/analyse_{n}.json'))['ref'])
    if O[0, 1] > O[-1, 1]: O = O[::-1]
    if n != 'Vase': O = O[(O[:, 1] > O[:, 1].min()+1.0) & (O[:, 1] < O[:, 1].max()-0.3)]
    else: O = O[O[:, 1] < -9]                                            # PV001 below the sideways lip
    O = O[np.r_[True, np.diff(np.maximum.accumulate(O[:, 1])) > 0]]
    return O
def score(C, O):
    d, _ = cKDTree(C).query(O); return np.sqrt(np.mean(d**2))*1000, d.max()*1000
S = lambda u: 0.5 - 0.5*np.cos(np.pi*np.clip(u, 0, 1))
def discs(O, h, err, rng, trial):
    z, r = O[:, 1], O[:, 0]; R = lambda q: np.interp(q, z, r) + rng.normal(0, err, np.shape(q))
    nodes = np.arange(z[0], z[-1] + h, h); a = np.array([(R(c+h/2) - R(c-h/2)) for c in nodes])
    r0 = R(z[0]); zz = np.linspace(z[0], z[-1], 6000)
    model = lambda a: r0 + sum(ai*S((zz - (c - h))/(2*h)) for ai, c in zip(a, nodes))
    r0 = r0 - (model(a)[0] - r0); C = model(a)
    if trial:                                                            # measure the cut at nodes, correct once
        e = np.interp(nodes, zz, C) - np.interp(nodes, z, r) + rng.normal(0, err, len(nodes))
        de = np.gradient(e, h)*h; a = a - de; C = model(a)
    return np.c_[C, zz], len(nodes)
def circle3(p, q, s):
    A = np.array([q - p, s - q]); b = 0.5*np.array([q@q - p@p, s@s - q@q]); c = np.linalg.solve(A, b); return c, np.hypot(*(p - c))
def arcs(O, n, err, rng):
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(O, axis=0).T))]; cuts = np.linspace(0, L[-1], n+1); C = []
    pt = lambda s: np.array([np.interp(s, L, O[:, 0]), np.interp(s, L, O[:, 1])]) + rng.normal(0, err, 2)
    for a, b in zip(cuts[:-1], cuts[1:]):
        c, R = circle3(pt(a), pt((a+b)/2), pt(b)); seg = O[(L >= a) & (L <= b)]
        ang = np.arctan2(seg[:, 1]-c[1], seg[:, 0]-c[0]); t = np.linspace(ang.min(), ang.max(), 400) if np.ptp(ang) < np.pi else np.unwrap(ang)
        C.append(c + R*np.c_[np.cos(t), np.sin(t)])
    return np.vstack(C)
L = [__doc__]
fits = {'Vase': 'cams cos_8 24 um (below lip); arc knobs 68 um', 'Vase-2': 'discs (over-top) see over_top_fit_Vase-2.txt; arc knobs 48', 'Vase-3': 'arc knobs 58', 'Vase-5': 'discs 12 um (12 discs); arc knobs 24'}
for n in ('Vase', 'Vase-2', 'Vase-3', 'Vase-5'):
    O = load(n); L.append(f'\n{n} (computer fits: {fits[n]})')
    for h in (3, 5, 8):
        for trial in (False, True):
            v = [discs(O, h, 0.05, np.random.default_rng(s), trial) for s in range(10)]
            sc = np.array([score(C, O) for C, _ in v]).mean(0)
            L.append(f'  discs by hand rule, every {h} mm ({v[0][1]} discs){" + 1 trial cut" if trial else "":15s}: rms {sc[0]:6.0f}  max {sc[1]:6.0f} um')
    for k in (8, 10, 14, 20):
        sc = np.array([score(arcs(O, k, 0.05, np.random.default_rng(s)), O) for s in range(10)]).mean(0)
        sc0 = score(arcs(O, k, 0.0, np.random.default_rng(0)), O)
        L.append(f'  arc knobs by compass, {k:2d} equal pieces: rms {sc[0]:6.0f}  max {sc[1]:6.0f} um   (perfect reading: {sc0[0]:.0f})')
print('\n'.join(L[1:])); open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hand_setup.txt'), 'w').write('\n'.join(L) + '\n')
