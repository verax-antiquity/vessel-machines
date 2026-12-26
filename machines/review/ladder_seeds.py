"""Roundness ladder (machines.py) repeated with 9 random seeds: median (range), um. The first version of paper 4 used seed 0 only, whose template error happened to be small.
python ladder_seeds.py > ladder_seeds.txt"""
import sys, os, numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import machines as M
def f(a): m = M.machine('Vase', **M.LADDER[a[0]][1], seed=a[1]); return [m['oval'], m['oor'], m['prof']]
if __name__ == '__main__':
    with Pool(3) as p: R = np.array(p.map(f, [(i, s) for i in range(6) for s in range(9)], 1)).reshape(6, 9, 3)
    print(__doc__); print(f"{'machine':60s}{'oval':>16s}{'out-of-round':>18s}{'profile':>14s}")
    for l, r in zip(M.LADDER, R): print(l[0].ljust(60) + ''.join(f'{np.median(r[:, k]):.0f} ({r[:, k].min():.0f}-{r[:, k].max():.0f})'.rjust(w) for k, w in enumerate((16, 18, 14))))
