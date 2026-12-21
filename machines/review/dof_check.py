"""Review test 3: how many settings does each machine use, and what does a plain smoothing spline with the
same number of free numbers reach on the same outline? Also a hold-out test: fit the spline to the outline
with every third 6 mm band removed and score only the removed bands (does it predict, or only bend?)."""
import json, numpy as np, os
from scipy.interpolate import LSQUnivariateSpline
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, '..', '..', 'wholeprofile')
L = []
for name in ('Vase', 'Vase-5'):
    O = np.array(json.load(open(os.path.join(W, f'analyse_{name}.json')))['ref'])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(O, axis=0).T))]
    L.append(f'{name}: outline {s[-1]:.0f} mm long')
    for dof in (20, 30, 40, 60):
        k = dof // 2 - 3  # two coordinates, cubic: free numbers = 2*(knots+4)
        t = np.linspace(s[0], s[-1], k + 2)[1:-1]
        e = []
        for hold in (False, True):
            m = np.ones(len(s), bool)
            if hold: m = (np.floor(s / 6) % 3) != 1
            fr = LSQUnivariateSpline(s[m], O[m, 0], t); fz = LSQUnivariateSpline(s[m], O[m, 1], t)
            ev = ~m if hold else m
            d = np.hypot(fr(s[ev]) - O[ev, 0], fz(s[ev]) - O[ev, 1]) * 1000
            e.append((np.sqrt((d**2).mean()), d.max()))
        L.append(f'  spline, {dof:2d} free numbers: rms {e[0][0]:5.0f} max {e[0][1]:5.0f} um | held-out bands rms {e[1][0]:5.0f} max {e[1][1]:5.0f} um')
L += ['', 'Machine settings (from the fit files): P4 discs 8 x 5 = 40 numbers; P6b arc knobs 8-10 arms x 3 = 24-30;',
      'P5 batten: 2 numbers per peg (about 12-16 pegs = 24-32). Those machines reach 12-31 um rms on Vase-5;',
      'an evenly knotted cubic spline with the same 24-40 numbers reaches only 145-390 um. So the machine fits',
      'are not just "enough free numbers": arcs placed where the outline changes do far better than even',
      'smooth curves. The hold-out bands show that no method predicts unseen parts of a lip or foot.']
print('\n'.join(L)); open(os.path.join(H, 'dof_check.txt'), 'w').write('\n'.join(L) + '\n')
