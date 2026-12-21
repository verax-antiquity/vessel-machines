"""Where is the Vase-3 arc-knob worst point (488 um)? Refit as refit_v23_arcknob.py, then report the outline points
with the largest error: their position (r, z), the arc they fall on, and how close they are to an arm hand-over."""
import json
src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'arcknob', 'pivot_sim.py')).read()
src = src.split("L=['P6b")[0].replace("p=np.array(D[nm][f'A1_{k}']['p']); n=int(k); O=load(nm)",
    "n=int(k); O=load(nm+'r'); p=fitA(O,n,1)[1]")
exec(src)
q, O, n = fit('Vase-3', '8'); w = np.exp(q[-1])
C = tool(q[:-1], n, w, 12000); d, i = cKDTree(C).query(O)
A, Ltot = arcs_from(q[:-1], n); br = [a['s0'] for a in A[1:]]
s = np.linspace(0, Ltot, 12000)[i]
L = [f'Vase-3r, 8 arms: rms {np.sqrt(np.mean(d**2))*1000:.0f} um, max {d.max()*1000:.0f} um',
     f'outline z {O[:,1].min():.1f} to {O[:,1].max():.1f} mm; arm hand-overs at path {np.round(br,1).tolist()} mm (hand-over {w:.1f} mm)']
for k in np.argsort(d)[::-1][:1]: pass
bad = d > 0.15
L.append(f'points over 150 um: {bad.sum()} of {len(d)}, z {O[bad,1].min():.1f} to {O[bad,1].max():.1f} mm' if bad.any() else 'none over 150 um')
for k in np.argsort(d)[::-1][:5]:
    arm = int(np.searchsorted(br, s[k])); near = min(abs(s[k] - b) for b in br)
    L.append(f'  err {d[k]*1000:4.0f} um at r {O[k,0]:.2f} z {O[k,1]:.2f} mm, arm {arm+1}, {near:.1f} mm of path from a hand-over')
# what else is at that height
k = np.argmax(d); zc = O[k,1]
L.append(f'outline radius range near z {zc:.1f}: ' + str(np.round(O[np.abs(O[:,1]-zc) < 1.5][:, 0], 2).tolist()[:12]))
print('\n'.join(L)); open('locate_v3_max.txt', 'w').write('\n'.join(L) + '\n')
json.dump(dict(q=q.tolist(), err=d.tolist()), open('locate_v3_max.json', 'w'))
