"""Arc knobs: making new vases from one design, and mixing tops and bottoms.
1 NUDGE ONE PIVOT of the P6b settings (pivot_sim.json) by 0.25-2 mm on the jar: how big is the step  is left at the joins?
2 NUDGE IN GROUPS: moves that keep every join smooth by geometry. (a) all pivots sideways = fatter/thinner. (b) the group above a place where the wall is upright,
  moved up = a straight band added. (c) the group above a join swung about that arc's own pivot = that arc made longer or shorter, the rest leans in or out.
3 MIX: every outline is upright at its widest point. Cut there, any top meets any bottom with no corner once the top group is moved sideways to the same width.
4 DO THE REAL VASES SHARE HALVES? Tops compared with tops, bottoms with bottoms, widest points lined up, same size.
Join step in um, corner in degrees.   python families.py > families.txt (also families.png)"""
DOC = __doc__; print(DOC)
import json, os, numpy as np, itertools
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
HERE_ = os.path.dirname(os.path.abspath(__file__)); src = open(HERE_ + '/pivot_sim.py').read(); exec(src.split('def fit(nm,k)')[0]); S = json.load(open(HERE_ + '/pivot_sim.json'))
print('1 ONE PIVOT NUDGED (sideways or up): the step at both its joins is simply as big as the nudge')
for d in (.25, 1):
    st = []
    for nm, D_ in S.items():
        q, n = np.array(D_['q']), D_['n']; A, L = arcs_from(q[:-1], n)
        for i in range(1, n - 1):
            for dc in ((d, 0), (0, d)):
                for j in (i, i + 1): u = np.array([A[j]['s0']]); st.append(np.hypot(*(pt(A[j - 1], u, dc if j - 1 == i else (0, 0)) - pt(A[j], u, dc if j == i else (0, 0)))[0]) * 1e3)
    print(f'   {d:4.2f} mm: step {min(st):.0f}-{max(st):.0f} um')
print('\n2 GROUP MOVES: largest step (um) and corner (deg) over all joins of all four vases')
rot = lambda p, c, f: c + (np.asarray(p) - c) @ np.array([[np.cos(f), np.sin(f)], [-np.sin(f), np.cos(f)]])
def arcs(nm):
    q, n = np.array(S[nm]['q']), S[nm]['n']; A, L = arcs_from(q[:-1], n); e = [a['s0'] for a in A[1:]] + [L]
    return [dict(c=a['c'], R=a['R'], a=a['th0'], b=a['th0'] + a['k'] * (x - a['s0'])) for a, x in zip(A, e)]
P1 = lambda a, t: a['c'] + a['R'] * np.array([np.sin(t), -np.cos(t)])
def sideways(A, d): return [dict(a, c=a['c'] + [d, 0]) for a in A], 0
def band(A, d):                                   # split the arc that passes through upright (widest point); lift all above it, a straight piece fills the gap
    i = max((i for i, a in enumerate(A) if min(a['a'], a['b']) <= np.pi / 2 <= max(a['a'], a['b'])), key=lambda i: P1(A[i], np.pi / 2)[0]); a = A[i]; up = np.array([0, d])
    lo, hi = P1(a, np.pi / 2), P1(a, np.pi / 2) + up
    return A[:i] + [dict(a, b=np.pi / 2), dict(line=(lo, hi), a=np.pi / 2, b=np.pi / 2), dict(a, c=a['c'] + up, a=np.pi / 2)] + [dict(x, c=x['c'] + up) for x in A[i + 1:]], 0
def swing(A, f):                                  # lengthen the arc holding the widest point by f, the rest swings about its pivot
    i = max(range(len(A)), key=lambda i: P1(A[i], (A[i]['a'] + A[i]['b']) / 2)[0]); c = A[i]['c']
    return A[:i] + [dict(A[i], b=A[i]['b'] + f)] + [dict(x, c=rot(x['c'], c, f), a=x['a'] + f, b=x['b'] + f) for x in A[i + 1:]], 0
def end(a, w): return a['line'][w] if 'line' in a else P1(a, a['ab'[w]])
def check(A): return max(np.hypot(*(end(x, 1) - end(y, 0))) for x, y in zip(A[:-1], A[1:])) * 1e3, max(abs(np.degrees(x['b'] - y['a'])) for x, y in zip(A[:-1], A[1:]))
def curve(A): return np.vstack([np.array(a['line']) if 'line' in a else np.array([P1(a, t) for t in np.linspace(a['a'], a['b'], 60)]) for a in A])
MOVES = [('all pivots sideways 8 mm', lambda A: sideways(A, 8)), ('all pivots sideways -8 mm', lambda A: sideways(A, -8)), ('straight band 20 mm', lambda A: band(A, 20)), ('top swung +10 deg', lambda A: swing(A, np.radians(10))), ('top swung -10 deg', lambda A: swing(A, np.radians(-10)))]
bad = arcs('Vase-5'); bad[3] = dict(bad[3], c=bad[3]['c'] + [1, 0]); print(f'   control, one pivot 1 mm out: {check(bad)[0]:.0f} um')
for t, m in MOVES: r = np.array([check(m(arcs(nm))[0]) for nm in S]).max(0); print(f'   {t:28s} step {r[0]:.3f} um, corner {r[1]:.4f} deg')

V = ('Vase', 'Vase-1', 'Vase-2r', 'Vase-3r', 'Vase-5'); NM = ('PV001', 'Vase-1', 'Vase-2', 'Vase-3', 'Vase-5')
def outline(v):
    O = np.array(json.load(open(HERE_ + f'/../../wholeprofile/analyse_{v}.json'))['ref']); O = O[::-1] if O[0, 1] > O[-1, 1] else O
    return O
def halves(O):
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(O, axis=0).T))]; u = np.arange(0, s[-1], .1); P = np.c_[np.interp(u, s, O[:, 0]), np.interp(u, s, O[:, 1])]; Q = np.c_[gaussian_filter1d(P[:, 0], 10, mode='nearest'), P[:, 1]]; i = int(Q[:, 0].argmax()); W = P[i] * 1; W[0] = Q[i, 0]
    return P[:i + 1] - [0, W[1]], P[i:] - [0, W[1]], W[0]
HV = [halves(outline(v)) for v in V]
print('\n3 MIX: corner and step at the join, every top on every bottom (25), from the scans themselves')
co, stp = [], []
for a, b in itertools.product(range(5), range(5)):
    B, T = HV[a][0], HV[b][1] + [HV[a][2] - HV[b][2], 0]
    s1 = np.polyfit(B[-30:, 1], B[-30:, 0], 2); s2 = np.polyfit(T[:30, 1], T[:30, 0], 2); co.append(abs(np.degrees(np.arctan(s1[1]) - np.arctan(s2[1])))); stp.append(abs(s1[2] - s2[2]) * 1e3)
co, stp = np.array(co).reshape(5, 5), np.array(stp).reshape(5, 5); off = ~np.eye(5, dtype=bool)
print(f'   own pairs: corner median {np.median(co[~off]):.2f} deg, step {np.median(stp[~off]):.0f} um | mixed pairs: corner median {np.median(co[off]):.2f}, worst {co[off].max():.2f} deg; step median {np.median(stp[off]):.0f}, worst {stp[off].max():.0f} um')
print('\n4 SHARED HALVES? rms mismatch, um, same size, widest points lined up, over the height both have')
def mis(X, Y): m = min(np.abs(X[:, 1]).max(), np.abs(Y[:, 1]).max()); X = X[np.abs(X[:, 1]) < m - .5]; d = cKDTree(Y).query(X)[0]; return np.sqrt((d ** 2).mean()) * 1e3
for h, t in ((0, 'bottoms'), (1, 'tops')): print(f'   {t}: ' + ', '.join(f'{NM[a]}/{NM[b]} {mis(HV[a][h] - [HV[a][2], 0], HV[b][h] - [HV[b][2], 0]):.0f}' for a, b in itertools.combinations(range(5), 2)))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(5, 5, figsize=(9, 10))
for a, b in itertools.product(range(5), range(5)):
    P = np.vstack([HV[a][0], HV[b][1] + [HV[a][2] - HV[b][2], 0]]); x = ax[a, b]; c = '#2b5fd9' if a == b else '#b98a4a'
    x.fill(np.r_[P[:, 0], -P[::-1, 0]], np.r_[P[:, 1], P[::-1, 1]], color=c, alpha=.85); x.set_aspect('equal'); x.set_xlim(-75, 75); x.set_ylim(-85, 85); x.axis('off')
    if a == 0: x.set_title(f'top: {NM[b]}', fontsize=9)
    if b == 0: x.text(-80, 0, f'bottom:\n{NM[a]}', fontsize=9, ha='right', va='center')
plt.tight_layout(); plt.savefig(HERE_ + '/families.png', dpi=130)

fig, ax = plt.subplots(1, 6, figsize=(12, 3.2)); A = arcs('Vase-5')
for x, (t, m) in zip(ax, [('the design', lambda A: (A, 0))] + MOVES):
    P = curve(m(A)[0]); x.fill(np.r_[P[:, 0], -P[::-1, 0]], np.r_[P[:, 1], P[::-1, 1]], color='#2b5fd9' if t == 'the design' else '#b98a4a', alpha=.85); x.set_aspect('equal'); x.set_xlim(-62, 62); x.set_ylim(-150, 150); x.autoscale(axis='y'); x.axis('off'); x.set_title(t, fontsize=8)
plt.tight_layout(); plt.savefig(HERE_ + '/nudges.png', dpi=130)
