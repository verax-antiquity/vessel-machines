"""The batten WITHOUT the pantograph. Strip, pegs and corner blocks at full size; the follower
touches the strip and the tool copies it 1:1 on a slide (so the follower's play and stick-slip reach the jar
undivided, and peg errors are not divided by 4).
Strip: a 1:1 strip that may bend to radius Rmin needs t = 2 * strain * Rmin. Strain limits used:
  green wood / split cane 0.8% ; work-hardened copper or bronze 0.3%.
Peg setting error: each peg off the drawn line by sd e (normal to it), 10 builds.
Then the loss chain (realistic mix) on PV001 with the follower losses undivided."""
import os, sys, numpy as np, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'batten', 'batten_blocks.py')
src = open(B).read().split("L=['Batten")[0].replace("/home/user/Jar-Maker/docs/wholeprofile/", os.path.join(H, '..', '..', 'wholeprofile') + '/')
ns = {}; exec(src, ns)
import scipy.interpolate as si
base = si.CubicSpline; rng = np.random.default_rng(0); SD = [0.0]
def jitter(x, y, **k):
    y = np.array(y, float)
    if SD[0]:
        g = np.gradient(y, axis=0); nrm = np.c_[-g[:, 1], g[:, 0]] / np.hypot(*g.T)[:, None]
        y = y + nrm * rng.normal(0, SD[0], len(y))[:, None]
    return base(x, y, **k)
ns['CubicSpline'] = jitter
L = ['Batten at full size, no pantograph. rms/max um, blocks; strip thickness for the strain limits.']
for Rmin in (15, 25, 40):
    L.append(f'Rmin {Rmin} mm: strip {2*0.008*Rmin:.2f} mm wood/cane or {2*0.003*Rmin:.2f} mm hammered copper')
    for nm in ('Vase', 'Vase-1', 'Vase-2r', 'Vase-3r', 'Vase-5'):  # r = re-framed outline
        O = ns['load'](nm); row = []
        for e in (0.0, 0.02, 0.05):
            SD[0] = e; R = [ns['run'](O, Rmin)[:3] for _ in range(1 if e == 0 else 10)]; R = np.mean(R, 0)
            row.append(f'peg sd {e:.2f}: {R[0]:4.0f}/{R[1]:4.0f}')
        L.append(f'  {nm:7s} {int(R[2]):2d} blocks | ' + ' | '.join(row)); print(L[-1], flush=True)
lc = os.path.join(H, '..', 'loss_chain_all.py'); s2 = open(lc).read().split("L = ['machine")[0]
g = {'__file__': lc}
with contextlib.redirect_stdout(io.StringIO()): exec(s2, g)
mix = dict(b=20, cg=20, W=50, s=5, T=10)
for lab, d in (('4:1 pantograph (play, stick-slip / 4)', dict(mix, b=mix['b']/4, s=mix['s']/4)), ('full size (undivided)', mix)):
    a = g['go'](g['RS'], C=20, **d); L.append(f'loss chain PV001, {lab:38s}: left {a[1]:.1f} um, bump {a[2]:.3f} mm')
print('\n'.join(L[-2:])); open(os.path.join(H, 'batten_full_size.txt'), 'w').write('\n'.join(L) + '\n')
