"""(Optional 4th argument: first choose the tilt that makes the handle-free slices roundest, stonevessel.bowl.tilt_search.)
Re-measure Vase-2 and Vase-3 in a correct frame. The standard set-up (find_axis) fails on these squat vases.
Here: start from the scan's own frame (already near the axis on both), then refine the axis twice through the
fitted slice centres (stonevessel.bowl.bowl_profiles). Writes a radius grid like the others (z, P, ang) and the
median oval and centre-line scatter, so it can be checked against paper 1 (Vase-2 18-48 um, Vase-3 9 um)."""
import sys, json, numpy as np, trimesh
from stonevessel.bowl import load, bowl_profiles, tilt_search
from stonevessel.profile_study import handle_angles
name, src, out = sys.argv[1:4]
m = load(src); c = m.bounds.mean(0); m.apply_translation([-c[0], -c[1], 0])
if len(sys.argv) > 4: print('tilt search', tilt_search(m, handle_angles(m)))
zs, P, ang, m2 = bowl_profiles(m, n_mer=120, refine=2)
json.dump(dict(z=zs.tolist(), P=np.where(np.isnan(P), None, P).tolist(), ang=np.asarray(ang).tolist()), open(out, 'w'))
m2.export(out.replace('.json', '_aligned.stl'))
Pz = P.T if P.shape[0] != len(zs) else P
a = np.radians(ang) if np.max(ang) > 7 else np.asarray(ang); ov = []
for r in Pz:
    k = np.isfinite(r)
    if k.mean() < .8: continue
    B = np.c_[np.ones(k.sum()), np.cos(a[k]), np.sin(a[k]), np.cos(2*a[k]), np.sin(2*a[k])]
    c = np.linalg.lstsq(B, r[k], rcond=None)[0]; ov.append(2*np.hypot(c[3], c[4])*1000)
print(name, P.shape, 'oval p-p median', round(np.median(ov)), 'um, range', round(np.percentile(ov, 10)), '-', round(np.percentile(ov, 90)))
