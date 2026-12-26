"""Can the lap work on a jar with handles? machines.py turns the jar full circles under a 120-degree lap, which would grind off
two lugs at 0 and 180 degrees. Here a bow rocks the jar so the block only covers the wall between the lugs, then the jar is turned
half round and the other side is done against the same stop. Start: M3 surface ('Vase' outline). Same lap model as machines.lap
except that the block is fed in steadily to a hard stop FEED below the
first high spot, the same stop for both sides (machines.lap feeds in for ever; with full turns that gives the paper's 37). Values in um, mean (min-max) of 6 runs,
median over heights, measured only on the wall away from the lugs (a wall right beside a lug is left as M3 cut it)."""
import numpy as np, json
from concurrent.futures import ProcessPoolExecutor
import machines as M
NT, th = M.NT, M.th; M3 = M.LADDER[2][1]; PEG = 30.; deg = 360 / NT; FEED = .15
def surface(seed):
    keep = {}; ls = np.linalg.lstsq
    def grab(X, s, rcond=None): keep['s'] = s.copy(); return ls(X, s, rcond=rcond)
    np.linalg.lstsq = grab
    try: M.machine('Vase', seed=seed, **M3)
    finally: np.linalg.lstsq = ls
    return keep['s']
def free(half): d = np.degrees(np.abs((th + np.pi / 2) % np.pi - np.pi / 2)); return d > half          # wall more than `half` degrees from a lug
def rock(s, span, half, shift=0., rng=None, play=.05, cut=.002, strokes=12000):
    s = s.copy(); w = int(span / deg); wob = (PEG / 2e3 * np.cos(2 * th))[:, None]; ok = free(half) if half else np.ones(NT, bool)
    lev = (s + wob)[ok].max(0); lo, hi = int(half / deg) + 1, int((180 - half) / deg) - w
    for n in range(strokes):
        m = strokes // 2 if half else strokes; fed = FEED * min(1, (n % m) / (.7 * m))
        side = n >= strokes // 2 if half else 0                       # first one side, then the other
        i0 = rng.integers(lo, max(lo + 1, hi + 1)) + side * NT // 2 if half else rng.integers(NT)
        idx = (i0 + np.arange(w)) % NT; e = play * np.sqrt(rng.random()); ph = rng.uniform(0, 2 * np.pi)
        ex = s[idx] + wob[idx] + e * np.cos(th[idx] - ph)[:, None] - (lev - fed + side * shift)[None, :]; s[idx] -= np.clip(ex, 0, cut)
    return s
def measure(s, half):
    k = free(half + 1) if half else np.ones(NT, bool); X = np.c_[np.ones(NT), np.cos(th), np.sin(th), np.cos(2 * th), np.sin(2 * th)][k]
    c3 = np.linalg.lstsq(X[:, :3], s[k], rcond=None)[0]; c = np.linalg.lstsq(X, s[k], rcond=None)[0]
    return np.median(2 * np.hypot(c[3], c[4])) * 1e3, np.median(np.ptp(s[k] - X[:, :3] @ c3, 0)) * 1e3
CASES = [('paper lap (machines.lap), no lugs', 0, -1, 0), ('no lap (M3), whole wall', 0, None, 0), ('full turns, 120 deg block (paper; no lugs)', 0, 120, 0), ('no lap (M3), wall between lugs', 20, None, 0),
         ('rocked between lugs, 120 deg block', 20, 120, 0), ('rocked between lugs, 90 deg block', 20, 90, 0), ('rocked between lugs, 60 deg block', 20, 60, 0),
         ('  wide lugs (30 deg each side), 90 deg block', 30, 90, 0), ('  second side stopped 20 um off, 90 deg block', 20, 90, .020), ('  second side stopped 50 um off, 90 deg block', 20, 90, .050)]
def one(seed):
    s0 = surface(seed); return [measure(s0 if sp is None else M.lap(s0.copy(), .02, rng=np.random.default_rng(seed), peg=PEG / 1e3) if sp == -1 else rock(s0, sp, h, sh, np.random.default_rng(seed)), h) for _, h, sp, sh in CASES]
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex: R = np.array(list(ex.map(one, range(6))))
    L = [__doc__, '', f"{'case':48s}{'oval':>16s}{'out-of-round':>18s}"]
    for i, c in enumerate(CASES): L.append(f'{c[0]:48s}' + ''.join(f'{R[:, i, j].mean():7.0f} ({R[:, i, j].min():.0f}-{R[:, i, j].max():.0f})'.rjust(16 + 2 * j) for j in (0, 1)))
    open('lap_handles.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[2:]))
