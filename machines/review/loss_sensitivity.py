"""Review test 4: vary one loss at a time (others at the realistic mix) and find where the round-the-jar
bump passes PV001's measured 0.03 mm and Vase-5's 0.05 mm, i.e. where the conclusion 'a loose analogue
machine still lands inside the scan' flips. Discs model (no machine-special term)."""
import os
_f = os.path.abspath(__file__); src = open(os.path.join(os.path.dirname(_f), '..', 'loss_chain_all.py')).read().split("L = ['machine")[0]
__file__ = os.path.join(os.path.dirname(_f), '..', 'loss_chain_all.py'); exec(src)
mix = dict(b=20, cg=20, W=50, s=5, T=10)
grid = dict(b=[0, 20, 50, 100, 200, 400], cg=[0, 20, 50, 100, 200, 400], W=[0, 50, 200, 500, 1000, 2000],
            s=[0, 5, 10, 20, 40, 80], T=[0, 10, 20, 50, 100, 200])
names = dict(b='backlash um', cg='frame give um/mm cut', W='tool wear um/job', s='stick-slip um', T='heat drift um')
L = ['loss varied (others realistic)     value -> left um / bump mm']
for k, vals in grid.items():
    row = []
    for v in vals:
        a = go(RS, **{**mix, k: v}); row.append(f'{v}: {a[1]:.0f}/{a[2]:.3f}')
    L.append(f'{names[k]:28s} ' + ' | '.join(row)); print(L[-1], flush=True)
open(os.path.join(os.path.dirname(_f), 'loss_sensitivity.txt'), 'w').write('\n'.join(L) + '\n')
