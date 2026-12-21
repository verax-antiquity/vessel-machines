"""Arc-knob (P6b) refit for Vase-2 and Vase-3 on their re-framed outlines (Vase-2r, Vase-3r).
Same fit and board-error model as arcknob/pivot_sim.py; start values from a fresh 8-arc fit (knob_test fitA, 1 blend) on the new outline."""
import sys, json
import os; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'arcknob', 'pivot_sim.py')).read()
src = src.split("L=['P6b")[0].replace("p=np.array(D[nm][f'A1_{k}']['p']); n=int(k); O=load(nm)",
    "n=int(k); O=load(nm+'r'); p=fitA(O,n,1)[1]")
exec(src)
import os; K = os.environ.get('ARMS', '8')
names = sys.argv[1:] or ['Vase-2', 'Vase-3']
L = []
for nm in names:
    q, O, n = fit(nm, K); w = np.exp(q[-1]); row = []
    for sd in (0, 0.05, 0.1, 0.2):
        R = []
        for b in range(10 if sd else 1):
            rng = np.random.default_rng(b); E = [(tuple(rng.normal(0, sd/4, 2)), rng.normal(0, sd/4)) for _ in range(n)]
            C = tool(q[:-1], n, w, 12000, E); d, _ = cKDTree(C).query(O); R.append((np.sqrt(np.mean(d**2))*1000, d.max()*1000))
        R = np.mean(R, 0); row.append(f'board sd {sd} mm: {R[0]:.0f}/{R[1]:.0f}')
    L.append(f'{nm}r {n} arms, hand-over {w:.1f} mm | ' + ' | '.join(row)); print(L[-1], flush=True)
open(f'refit_v23_arcknob_{"_".join(names)}' + ('' if K == '8' else f'_{K}arms') + '.txt', 'w').write('\n'.join(L) + '\n')
