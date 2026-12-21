"""Figures A-D for paper 4 (target vessel; machine outlines vs scan; arcs vs sines; pivot wobble -> oval).
Fig. 0 needs the radius grids from the scan pipeline (SVM_WORK); the rest use saved results."""
import os, sys, json, io, contextlib, numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.spatial import cKDTree
D = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))   # repo root
sys.path.insert(0, D); from vmpaths import WORK as W
os.chdir(os.path.dirname(os.path.abspath(__file__)))
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
INK, A1, A2, A3, GR = '#1f2937', '#2563eb', '#d97706', '#059669', '#9ca3af'
ref = lambda n: np.array(json.load(open(f'{D}/wholeprofile/analyse_{n}.json'))['ref'])

# ---- Fig. 0: the target, PV001
O = ref('Vase'); g = json.load(open(f'{W}/oor/Vase.json'))
P = np.array([[np.nan if v is None else v for v in r] for r in g['P']], float); z = np.array(g['z'])
if P.shape[0] != len(z): P = P.T
th = np.asarray(g['ang'], float); th = np.radians(th) if th.max() > 7 else th
from scipy.signal import medfilt
ov, ang2, hh = [], [], []
for i in range(len(z)):
    r = P[i]; k = np.isfinite(r)
    if k.mean() < 0.9: continue
    rr = medfilt(r[k], 5); t = th[k]; A = np.c_[np.ones(k.sum()), np.cos(t), np.sin(t), np.cos(2*t), np.sin(2*t)]
    c = np.linalg.lstsq(A, rr, rcond=None)[0]; ov.append(2*np.hypot(c[3], c[4])*1000); ang2.append(np.arctan2(c[4], c[3])/2); hh.append(z[i])
ov, ang2, hh = map(np.array, (ov, ang2, hh)); fh = (hh - z.min())/np.ptp(z); body = (fh > .1) & (fh < .9)
f = plt.figure(figsize=(7.2, 3.4))
a = f.add_axes([0.06, 0.14, 0.22, 0.76]); a.plot(O[:, 0], O[:, 1], color=INK); a.plot(-O[:, 0], O[:, 1], color=INK)
a.set_aspect('equal'); a.set_xlabel('radius, mm'); a.set_ylabel('height, mm'); a.set_title('PV001 outline', loc='left', fontsize=9)
b = f.add_axes([0.38, 0.14, 0.3, 0.76]); b.plot(ov[body], fh[body]*100, color=A1, lw=1)
m = np.median(ov[body]); b.axvline(m, color=INK, ls='--', lw=.8); b.text(m+2, 47, f'median {m:.0f} µm', fontsize=8)
b.set_xlabel('oval (2-lobe), µm peak to peak'); b.set_ylabel('% of height (measured from one end)'); b.set_xlim(0, None)
b.set_title('Oval along the body', loc='left', fontsize=9)
p = f.add_axes([0.72, 0.2, 0.26, 0.6], projection='polar'); tt = np.linspace(0, 2*np.pi, 361); phi = np.median(ang2[body]); X = 500/45
p.plot(tt, 1 + (m/2/1000)*np.cos(2*(tt - phi))*X, color=A1, lw=1.6); p.plot(tt, np.ones_like(tt), color=GR, ls=':', lw=.8)
p.set_ylim(0, 1.5); p.set_yticks([]); p.set_xticks([]); p.spines['polar'].set_visible(False)
p.set_title(f'Median oval, exaggerated ×500\n(dotted: true circle)', fontsize=8)
f.savefig('fig0_target.png', dpi=200)

# ---- Fig. 2b: three machines against the Vase-5 scan
S = ref('Vase-5'); S = S[np.argsort(S[:, 1])]; S = S[(S[:, 1] > S[:, 1].min()+1) & (S[:, 1] < S[:, 1].max()-0.3)]
bat = np.vstack([np.array(p['pts']) for p in json.load(open(f'{D}/machines/batten/bb_Vase-5.json'))['pieces']])
ps = open(f'{D}/machines/arcknob/pivot_sim.py').read(); ps = ps[:ps.index('def fit(')]
an = {}; exec(ps, an); r5 = json.load(open(f'{D}/machines/arcknob/pivot_sim.json'))['Vase-5']; qa = np.array(r5['q'])
arc = an['tool'](qa[:-1], r5['n'], np.exp(qa[-1]), 12000)
if np.median(arc[:, 1]) < 0 <= np.median(S[:, 1]): arc = arc * [1, -1]
src = open(f'{D}/machines/cams/over_top_fit.py').read(); src = src[:src.index('out={}')]
ns = {}; sys.argv = ['x', 'Vase-5']
with contextlib.redirect_stdout(io.StringIO()): exec(src, ns)
q = np.array(json.load(open(f'{D}/machines/cams/over_top_fit_Vase-5.json'))['12']['p']); zz = ns['zz']
dsc = np.c_[ns['model'](q, 12, zz)[0], zz]
f, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.6), gridspec_kw={'width_ratios': [1, 2.2]})
a.plot(S[:, 0], S[:, 1], color=INK, lw=2.5, label='scan'); a.set_aspect('equal'); a.set_xlabel('radius, mm'); a.set_ylabel('height, mm')
for M, c, l in ((bat, A1, 'P5 batten'), (dsc, A2, 'P4 discs (12)'), (arc, A3, 'P6b arc knobs')):
    a.plot(M[:, 0], M[:, 1], color=c, lw=.8)
    d, i = cKDTree(M).query(S); sg = np.sign(M[i, 0] - S[:, 0]); e = d*sg*1000
    b.plot(S[:, 1], e, color=c, lw=1, label=f'{l}: {np.sqrt(np.mean(e**2)):.0f} µm rms')
b.axhspan(-15, 15, color=GR, alpha=.15, lw=0); b.text(S[0, 1], 17, 'scanner floor ~±15 µm', fontsize=7, color='#555')
b.axhline(0, color=INK, lw=.5); b.set_xlabel('height, mm'); b.set_ylabel('machine − scan, µm (+ = proud)'); b.legend(frameon=False, fontsize=8)
a.set_title('Vase-5 outline', loc='left', fontsize=9); b.set_title('Error along the outline (body; handles excluded)', loc='left', fontsize=9)
f.tight_layout(); f.savefig('fig2b_fits.png', dpi=200)

# ---- Fig. 5b: arcs vs sine sums
pf = json.load(open(f'{D}/analog/profile_fits.json'))
f, a = plt.subplots(figsize=(5.6, 3.4))
for n, d in pf.items():
    lab = n == 'Vase'
    a.plot(d['budgets'], np.array(d['sines'])*1000, 'o-', color=A2, alpha=.8, lw=1, label='sum of cosine waves' if lab else None)
    a.plot(d['budgets'], np.array(d['arcs'])*1000, 's-', color=A1, alpha=.8, lw=1, label='chain of smoothly joined arcs' if lab else None)
a.set_yscale('log'); a.set_xlabel('number of settings'); a.set_ylabel('fit error, µm rms (log)'); a.set_xticks(pf['Vase']['budgets'])
a.axhspan(6, 15, color=GR, alpha=.2, lw=0); a.text(15.2, 9, 'scanner\nfloor', fontsize=7, color='#555', va='center')
a.legend(frameon=False, fontsize=8); a.set_title('Arcs fit outlines far better than waves (5 vessels)', loc='left', fontsize=9)
f.tight_layout(); f.savefig('fig5b_arcs_vs_waves.png', dpi=200)

# ---- Fig. 1b: pivot wobble -> oval (M4: index plate, slide, lap 20 um)
sys.path.insert(0, f'{D}/machines'); sys.argv = ['x']
with contextlib.redirect_stdout(io.StringIO()):
    msrc = open(f'{D}/machines/machines.py').read(); mns = {'__name__': 'figs'}; exec(msrc.split('\nfor ')[0].split('if __name__')[0], mns)
wob = [0, 5, 10, 20, 30, 50, 80]; res = []
for w in wob:
    v = [mns['machine']('Vase', stops=360, index_deg=0.1, reach_um=20, play_um=50, peg_oval_um=w, tmpl_um=50, lap_grit_um=20, seed=s)['oval'] for s in range(3)]
    res.append((np.mean(v), np.min(v), np.max(v)))
res = np.array(res); f, a = plt.subplots(figsize=(5.2, 3.4))
a.axhspan(11, 38, color=A1, alpha=.12, lw=0); a.text(1, 33, 'UnchartedX ovals 11-38 µm', fontsize=7, color=A1)
a.plot(wob, wob, color=GR, ls=':', lw=1, label='oval = wobble'); a.errorbar(wob, res[:, 0], yerr=[res[:, 0]-res[:, 1], res[:, 2]-res[:, 0]], fmt='o-', color=INK, capsize=3, label='simulated M4 (3 runs)')
a.set_xlabel('pivot 2-per-turn wobble, µm'); a.set_ylabel('oval in the finished jar, µm'); a.legend(frameon=False, fontsize=8, loc='lower right')
a.set_title('The pivot\'s wobble is copied into the jar as its oval', loc='left', fontsize=9); f.tight_layout(); f.savefig('fig1b_wobble_oval.png', dpi=200)
print('wobble->oval', np.round(res[:, 0], 1))
