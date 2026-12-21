"""Review fix: the out-of-round target in the same measure as the roundness ladder (section 4):
peak-to-peak radius after removing the centre offset only (so it includes the oval), per height over the
body (10-90%), median over heights. Also with the oval removed (higher lobes). Radii median-filtered over
5 angle steps, as in the ladder simulation. Includes scan noise, so it is an upper bound on the vessel."""
import json, os, numpy as np
from scipy.signal import medfilt
S = os.environ['SVM_WORK'] + '/oor/'; L = []
for n in ['Vase', 'Vase-1', 'Vase-2', 'Vase-3', 'Vase-5', 'SYN-Vase', 'SYN-Vase-5']:
    g = json.load(open(S + n + '.json')); z = np.array(g['z']); a = np.array(g['ang'])
    P = np.array([[np.nan if v is None else v for v in r] for r in g['P']], float)
    if a.max() > 7: a = np.radians(a)
    if P.shape[0] != len(z): P = P.T
    pp, ho = [], []
    for i in range(int(.1*len(z)), int(.9*len(z))):
        r = P[i]; m = np.isfinite(r)
        if m.mean() < .9: continue
        rr = medfilt(np.interp(a, a[m], r[m]), 5)
        A = np.c_[np.ones_like(a), np.cos(a), np.sin(a)]; res = rr - A @ np.linalg.lstsq(A, rr, rcond=None)[0]
        B = np.c_[np.cos(2*a), np.sin(2*a)]; hi = res - B @ np.linalg.lstsq(B, res, rcond=None)[0]
        pp.append(np.ptp(res)); ho.append(np.ptp(hi))
    L.append(f'{n:7s} out-of-round p-p {np.median(pp)*1000:5.0f} um   higher lobes p-p {np.median(ho)*1000:5.0f} um')
print('\n'.join(L)); open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'oor_target.txt'), 'w').write('\n'.join(L) + '\n')
