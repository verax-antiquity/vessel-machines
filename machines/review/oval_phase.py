"""Review test 5: is the oval's direction steady up each vessel? Pivot wobble (or any cause fixed to the work
holding) predicts one direction at all heights; handwork turning the jar between sessions predicts drift.
Per height (body 10-90%): median-filter over angle, fit off-centre + oval, keep oval size and direction.
Steadiness R = |mean of exp(2i*direction)| weighted by oval size (1 = one direction, ~0 = random).
Also R for the lower and upper halves separately, and the difference in direction between them."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
import io, contextlib, json, glob, os, sys, numpy as np
from scipy.signal import medfilt
with contextlib.redirect_stdout(io.StringIO()):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..')); from vmpaths import SVM_ANALYSIS, WORK; sys.path.insert(0, os.path.join(SVM_ANALYSIS, 'modref')); from compare import group
S = WORK + '/oor/'
def phase(n):
    g = json.load(open(S + n + '.json')); z = np.array(g['z'])
    P = np.array([[np.nan if v is None else v for v in r] for r in g['P']], float)
    if P.shape[0] != len(z): P = P.T
    th = np.asarray(g['ang'], float); th = np.radians(th) if th.max() > 7 else th
    out = []
    for i in range(len(z)):
        f = (z[i] - z.min()) / np.ptp(z); r = P[i]; k = np.isfinite(r)
        if not (.1 < f < .9) or k.mean() < .9: continue
        t = th[k]; A = np.c_[np.ones(k.sum()), np.cos(t), np.sin(t), np.cos(2*t), np.sin(2*t)]
        c = np.linalg.lstsq(A, medfilt(r[k], 5), rcond=None)[0]; out.append((f, 2*np.hypot(c[3], c[4])*1000, np.arctan2(c[4], c[3])))
    return np.array(out)
def R(a): return float(np.abs(np.sum(a[:, 1]*np.exp(1j*a[:, 2]))) / np.sum(a[:, 1])) if len(a) else np.nan
rows = []
for f in sorted(glob.glob(S + '*.json')):
    n = os.path.basename(f)[:-5]
    try: a = phase(n)
    except Exception: continue
    if len(a) < 20: continue
    lo, hi = a[a[:, 0] < .5], a[a[:, 0] >= .5]
    d = np.degrees(np.angle(np.sum(hi[:, 1]*np.exp(1j*hi[:, 2])) / np.sum(lo[:, 1]*np.exp(1j*lo[:, 2])))) / 2
    rows.append((group(n) or 'other', n, np.median(a[:, 1]), R(a), R(lo), R(hi), abs(d)))
L = [__doc__, f'{"group":14s} {"scan":22s} {"oval um":>8s} {"R all":>6s} {"R low":>6s} {"R high":>7s} {"low-high deg":>12s}']
for r in sorted(rows): L.append(f'{r[0]:14s} {r[1]:22s} {r[2]:8.0f} {r[3]:6.2f} {r[4]:6.2f} {r[5]:7.2f} {r[6]:12.0f}')
L.append('\nGroup medians:')
for g in sorted(set(r[0] for r in rows)):
    x = np.array([r[2:] for r in rows if r[0] == g])
    L.append(f'{g:14s} n={len(x):3d}  oval {np.median(x[:,0]):5.0f} um  R all {np.median(x[:,1]):.2f}  low {np.median(x[:,2]):.2f}  high {np.median(x[:,3]):.2f}  low-high {np.median(x[:,4]):3.0f} deg')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'oval_phase.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[-12:])); print('\n'.join(l for l in L if 'UnchartedX' in l))
