"""Do the Vase-2 / Vase-3 outlines used by the machine fits (cut along the failed standard axis) differ from
the outline in a correct frame? New outline = median radius over the handle-free angles at each height from
the re-framed grid (reframe.py). Compared over the body heights both cover, after the best shift in height
and radius; distance measured normal to the curve (the two frames have different origins). Reports rms and max difference."""
import json, os, numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize
H = os.path.dirname(os.path.abspath(__file__)); W = os.environ['SVM_WORK']
L = []
for n in ('Vase-2', 'Vase-3'):
    O = np.array(json.load(open(os.path.join(H, '..', '..', 'wholeprofile', f'analyse_{n}.json')))['ref'])
    g = json.load(open(f'{W}/oor2/{n}.json')); z = np.array(g['z'])
    P = np.array([[np.nan if v is None else v for v in r] for r in g['P']], float); P = P.T if P.shape[0] != len(z) else P
    r = np.nanmedian(P, 1); z = z - z.min()
    o = O[np.argsort(O[:, 1])]; o = o[np.r_[True, np.diff(o[:, 1]) > 0]]
    t = np.linspace(0, 1, 20000); D = np.c_[np.interp(t, np.linspace(0, 1, len(o)), o[:, 0]), np.interp(t, np.linspace(0, 1, len(o)), o[:, 1])]; T = cKDTree(D)
    def cost(p, ret=False):
        zz = z + p[0]; m = (zz > o[0, 1] + 2) & (zz < o[-1, 1] - 2)
        if m.sum() < 20: return 1e9
        dd, i = T.query(np.c_[r[m] + p[1], zz[m]]); d = dd * np.sign(D[i, 0] - r[m] - p[1])
        return d if ret else np.mean(d**2)
    best = min((minimize(cost, [s, 0], method='Nelder-Mead') for s in np.linspace(-20, 20, 41)), key=lambda q: q.fun)
    d = cost(best.x, True)
    L.append(f'{n}: body {len(d)} heights; normal distance rms {np.sqrt(np.mean(d**2))*1000:.0f} um, max {np.abs(d).max()*1000:.0f} um '
             f'(shift dz {best.x[0]:.2f} mm, dr {best.x[1]*1000:.0f} um)')
print('\n'.join(L)); open(os.path.join(H, 'outline_frame_check.txt'), 'w').write('\n'.join(L) + '\n')

# Does the frame change the machine fit? Batten + corner blocks (P5 model) on the body part of each outline,
# old frame vs re-framed, same heights, Rmin 15 mm (full size, no pantograph).
src = open(os.path.join(H, '..', 'batten', 'batten_blocks.py')).read().split("L=['Batten")[0]
ns = {}; exec(src.replace("/home/user/Jar-Maker/docs/wholeprofile/", os.path.join(H, '..', '..', 'wholeprofile') + '/'), ns)
for n in ('Vase-2', 'Vase-3'):
    O = ns['load'](n); g = json.load(open(f'{W}/oor2/{n}.json')); z = np.array(g['z'])
    P = np.array([[np.nan if v is None else v for v in r] for r in g['P']], float); P = P.T if P.shape[0] != len(z) else P
    N = np.c_[np.nanmedian(P, 1), z - z.min()]; N = N[np.isfinite(N[:, 0])]
    zlo, zhi = np.percentile(N[:, 1], [10, 90]); N = N[(N[:, 1] > zlo) & (N[:, 1] < zhi)]
    Ob = O[(O[:, 1] > O[:, 1].min() + (zlo - N[:, 1].min() + 10)) & (O[:, 1] < O[:, 1].min() + zhi)]
    Ob = Ob[Ob[:, 0] > np.percentile(Ob[:, 0], 5)] if len(Ob) > 50 else Ob
    a = ns['run'](N, 15)[:3]; b = ns['run'](Ob[np.argsort(Ob[:, 1])], 15)[:3]
    L.append(f'{n} body, batten Rmin 15: re-framed outline {a[0]:.0f}/{a[1]:.0f} um ({a[2]} blocks); old frame {b[0]:.0f}/{b[1]:.0f} um ({b[2]} blocks)')
print('\n'.join(L[-2:])); open(os.path.join(H, 'outline_frame_check.txt'), 'w').write('\n'.join(L) + '\n')
