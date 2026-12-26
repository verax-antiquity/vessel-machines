"""Can hand rubbing leave the wall between the handles as cleanly curved as the scans show? Scored like band_block_or_hand.py: own best arc per side, 10 mm clear of
the handles; left = rms after the arc (um), bow = middle against the ends on a body-centred circle (um).
Scans, 10 sides: left 11-48 um (median 20), |bow| 8-105 um (median 84); body treated the same: left 6-22.
Model, along the curve only (a rubbing stone is taller than the 12-18 mm band, so height is averaged): one side, 140 deg of a 45 mm radius (110 mm).
A rubbing stone of face width w rests on the wall by itself (free to sink and tilt, elastic contact of depth 'soft'), so high spots under it go first; it wears too
(wear = stone lost / wall lost) and so shapes itself to the wall. Bout = rubbing at one spot, taking 'bout' um on average, then the maker moves on.
Where: random, times a personal habit (smooth uneven preference of +-habit). Checking: after each layer of about 30 um the maker compares the wall with a
template (error 'gauge' um rms, new each time, smooth over 15 mm) and works more where it reads high; none = never checks. Start: rough wall, 100 um rms lumps
of about 5 mm. Total taken off: stock. Guided block: same stone, but its position and tilt are held by a guide with 'play', on an arc whose centre is off. 60 runs each.
Real pressure, habit and gauge errors are NOT known: the ranges are guesses, wide on purpose. No scan noise is added (it would add about 6 um in quadrature)."""
import sys, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
DX, R, LEN, N = .5, 45., 110., 60; x = np.arange(0, LEN, DX); n = len(x); CORE = (x > 10) & (x < LEN - 10); th = (x - LEN / 2) / R
def smooth(rng, corr, m=N):
    k = np.exp(-.5 * (np.arange(-4 * corr, 4 * corr + DX, DX) / corr)**2); w = rng.normal(size=(m, n + len(k) - 1)); y = np.array([np.convolve(q, k, 'valid') for q in w]); return y / np.sqrt((k**2).sum())
def score(h):
    q = h[:, CORE] * 1e3; A = np.c_[np.ones(CORE.sum()), np.cos(th[CORE]), np.sin(th[CORE])]; e = q.T - A @ np.linalg.lstsq(A, q.T, rcond=None)[0]; t = th[CORE] / th[CORE].max(); return np.sqrt((e**2).mean(0)), -np.polyfit(t, q.T, 2)[0]
def run(a):
    name, w, soft, bout, habit, gauge, stock, wear, guide = a; rng = np.random.default_rng(7); m = int(w / DX); ofs = np.arange(m); u = (ofs - (m - 1) / 2) / (m / 2); h = .1 * smooth(rng, 2.5); st = np.zeros((N, m)); pref = np.exp(habit * smooth(rng, 15)); r = np.arange(N)[:, None]; nc = n - m + 1; mid = (m - 1) // 2
    box = lambda f: np.array([np.convolve(q, np.ones(m) / m, 'valid') for q in f])
    layer = max(1, int(.03 * LEN / w / (bout * 1e-3))); total = int(stock * LEN / w / (bout * 1e-3)); P = box(pref); off = rng.normal(size=(N, 3)) * [.0, .05, .05]
    for b in range(total):
        if b % layer == 0:
            Q = P.copy()
            if gauge is not None: g = h - h.mean(1)[:, None] + gauge * 1e-3 * smooth(rng, 15); g -= g.mean(1)[:, None]; Q = P * np.exp(np.clip(box(g) / .03, -4, 4))
            C = np.cumsum(Q, 1); C /= C[:, -1:]
        i = (C < rng.random((N, 1))).sum(1).clip(0, nc - 1); idx = i[:, None] + ofs; s = h[r, idx] - st
        if guide is None:                      # free stone: find sink a and tilt t with mean pressure depth = soft and no net moment
            a0, t0 = s.mean(1) - soft * 1e-3, np.zeros(N)
            for _ in range(12):
                p = s - a0[:, None] - t0[:, None] * u; k = p > 0; p = p * k; S0, S1, S2 = k.sum(1) + .3, (k * u).sum(1), (k * u * u).sum(1) + .1; f, g1 = p.sum(1) - m * soft * 1e-3, (p * u).sum(1); D = S0 * S2 - S1**2 + 1e-9; a0 += .8 * (f * S2 - g1 * S1) / D; t0 += .8 * (g1 * S0 - f * S1) / D
            p = np.clip(s - a0[:, None] - t0[:, None] * u, 0, None)
        else:                                  # guided: stone face runs on an arc set by the guide, sinking steadily to its stop
            arc = off[:, 1:2] * np.cos(th[idx]) * 2 + off[:, 2:3] * np.sin(th[idx]) * 2 - stock * min(1, 1.25 * b / total) + guide * 1e-3 * (rng.normal(size=(N, 1)) + rng.normal(size=(N, 1)) * u); p = np.clip(s - arc, 0, None)
        z = p.mean(1)[:, None]; rem = p / np.maximum(z, 1e-9) * bout * 1e-3 if guide is None else p * .5
        h[r, idx] -= rem
        st += wear * rem if guide is None else 0; st -= st.mean(1)[:, None]
    l, bo = score(h); return a, l, bo
def main():
    K = []
    for w, t in ((5, 'narrow or flat stone, 5 mm touching'), (20, '20 mm stone worn to the curve'), (40, '40 mm stone worn to the curve'), (60, '60 mm stone worn to the curve')):
        for g, gt in ((None, 'never checks'), (100, 'checks, gauge +-100 um'), (30, 'checks, gauge +-30 um')): K.append((f'{t}; {gt}', w, 10, 3, .3, g, .5, .3, None))
    b = lambda nm, **q: K.append(tuple({**dict(name='  ' + nm, w=40, soft=10, bout=3, habit=.3, gauge=100, stock=.5, wear=.3, guide=None), **q}.values()))
    b('40 mm, gauge 100: soft pad (50 um give)', soft=50); b('  very hard contact (3 um)', soft=3); b('  long bouts (10 um each)', bout=10); b('  short bouts (1 um)', bout=1); b('  no habit', habit=0.); b('  strong habit', habit=.6); b('  1.5 mm taken off', stock=1.5); b('  stone does not wear', wear=0.); b('  stone wears as fast as wall', wear=1.); b('  never checks, 1.5 mm off', gauge=None, stock=1.5)
    for p in (5, 20): b(f'guided block 40 mm, {p} um play', guide=p, gauge=None, habit=0.)
    real = np.array([11, 20, 21, 48, 30, 36, 15, 29, 15, 17]); T = [__doc__, '', f"{'case':62s}{'left um: median (5-95%)':>26s}{'|bow| um':>18s}   {'<=20':>5s}{'<=48':>6s}"]
    with ProcessPoolExecutor(4) as ex:
        for a, l, bo in ex.map(run, K): bo = np.abs(bo); T.append(f'{a[0]:62s}{np.median(l):10.0f} ({np.percentile(l,5):3.0f}-{np.percentile(l,95):4.0f}){"":4s}{np.median(bo):6.0f} ({np.percentile(bo,5):3.0f}-{np.percentile(bo,95):4.0f})   {np.mean(l<=20)*100:4.0f}%{np.mean(l<=48)*100:5.0f}%')
    open(os.path.splitext(os.path.abspath(__file__))[0] + '.txt', 'w').write('\n'.join(T) + '\n'); print('\n'.join(T[2:]))
if __name__ == '__main__': main()
