"""Review fix: a hand-lap finishing pass on the batten's worst joins (Vase-5, body).
Lapping only removes stone. Model: a lap L mm long rides the surface and takes off whatever stands proud of
the lowest points it bridges (a grey-scale opening of the error with a window L, then smoothed by the lap).
Hollows stay; the outline ends up slightly undersize, which is fine (re-scaling not needed for the shape
error we report: we remove the mean offset). Report rms/max before and after, and stone removed."""
import json, os, numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import grey_opening, uniform_filter1d
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', '..')
S = np.array(json.load(open(os.path.join(D, 'wholeprofile', 'analyse_Vase-5.json')))['ref']); S = S[np.argsort(S[:, 1])]
S = S[(S[:, 1] > S[:, 1].min()+1) & (S[:, 1] < S[:, 1].max()-0.3)]
bat = np.vstack([np.array(p['pts']) for p in json.load(open(os.path.join(D, 'machines', 'batten', 'bb_Vase-5.json')))['pieces']])
d, i = cKDTree(bat).query(S); e = d * np.sign(bat[i, 0] - S[:, 0]) * 1000
z = S[:, 1]; zz = np.linspace(z.min(), z.max(), 2000); ee = np.interp(zz, z, e); dz = zz[1] - zz[0]
def st(x): x = x - x.mean(); return f'rms {np.sqrt(np.mean(x**2)):4.0f}  max {np.abs(x).max():4.0f} um'
L = [f'Vase-5 batten, body only: as cut {st(ee)}']
for Lm in (2, 5, 10, 20):
    w = max(3, int(Lm / dz)); f = uniform_filter1d(grey_opening(ee, size=w), w)
    f = np.minimum(f, ee)
    L.append(f'  lap {Lm:2d} mm long: {st(f)}   stone removed up to {(ee - f).max():4.0f} um')
L.append('A short lap takes the proud joins down to the hollows beside them; the hollows set what is left.')
print('\n'.join(L)); open(os.path.join(H, 'batten_finish.txt'), 'w').write('\n'.join(L) + '\n')
