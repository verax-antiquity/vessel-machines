"""What does tumbling in sand do to the simulated jars? (author's idea: a sand drum turned by the river)
Free abrasion wears each spot in proportion to its curvature, so it acts as a blur along the wall of width w = sqrt(2 beta t)
(same model as ../analog/tumble_budget.py; the edges of the Vase scan allow w of about 0.54-0.62 mm).
Machines M1-M4 as in machines.py, but 2880 points round so that single tool passes are resolved.
marks = p-p of what is left after removing everything slower than 30 waves a turn. All in um, median over heights."""
import numpy as np, json, sys
from concurrent.futures import ProcessPoolExecutor
import machines as M
NT = 2880; M.NT = NT; M.th = np.linspace(0, 2 * np.pi, NT, endpoint=False)
KW = [('M1 peg, 36 notches', M.LADDER[0][1]), ('M2 stone pivot, 120', M.LADDER[1][1]), ('M3 360 holes, stone frame', M.LADDER[2][1]), ('M4 = M3 + lap', M.LADDER[3][1])]
W = [0, .3, .6, 1.2, 2.5, 5.0]
def surface(kw, seed):
    keep = {}; ls = np.linalg.lstsq
    def grab(X, s, rcond=None): keep['s'] = s.copy(); return ls(X, s, rcond=rcond)
    M.np.linalg.lstsq = grab
    try: M.machine('Vase', seed=seed, **kw)
    finally: M.np.linalg.lstsq = ls
    return keep['s']
def blur(s, w):
    k = np.fft.rfftfreq(NT, 1 / NT)[:, None]; R = s.mean(0)[None, :]
    return np.fft.irfft(np.fft.rfft(s, axis=0) * np.exp(-.5 * (w * k / R) ** 2), NT, axis=0)
def measure(s):
    F = np.fft.rfft(s, axis=0); oval = 4 * np.abs(F[2]) / NT
    G = F.copy(); G[:2] = 0; H = F.copy(); H[:30] = 0
    return [float(np.median(q) * 1e3) for q in (oval, np.ptp(np.fft.irfft(G, NT, axis=0), 0), np.ptp(np.fft.irfft(H, NT, axis=0), 0))]
def one(a):
    (lbl, kw), seed = a; s = surface(kw, seed); mid = s.shape[1] // 2; t = s[:, mid]; F = np.fft.rfft(t); F[:2] = 0
    return lbl, [measure(blur(s, w)) for w in W], np.fft.irfft(F, NT)[::4].tolist()
if __name__ == '__main__':
    jobs = [(k, s) for k in KW for s in range(3)]
    with ProcessPoolExecutor(4) as ex: R = list(ex.map(one, jobs))
    L = [__doc__, '', 'mean of 3 runs; w = how far the sand blurs the wall (0.6 mm = as much as the scanned edges allow)']; tr = {}
    for lbl, _ in KW:
        rs = [r for r in R if r[0] == lbl]; m = np.mean([r[1] for r in rs], 0); tr[lbl] = rs[0][2]
        L += ['', f'{lbl:28s}' + ''.join(f'  w={w:<4}' for w in W)] + [f'  {n:26s}' + ''.join(f'{m[i][j]:8.0f}' if m[i][j] >= 10 else f'{m[i][j]:8.1f}' for i in range(len(W))) for j, n in enumerate(('oval', 'out-of-round', 'tool marks'))]
    open('tumble_finish.txt', 'w').write('\n'.join(L) + '\n'); json.dump(tr, open('tumble_finish.json', 'w')); print('\n'.join(L[2:]))
