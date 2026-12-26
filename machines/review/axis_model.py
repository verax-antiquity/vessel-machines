"""Axis from slice centres, with the wall slope included. For a body of revolution r(z) whose axis is shifted by c and tilted by a small t, the best
circle in a flat slice at height z is centred at c + t (z + r r'), not at c + t z. On a squat, sphere-like body the difference is large.
fit(z, r, rp, X, Y, use) -> functions giving the centre at any row, tilt (deg), residuals (mm)."""
import numpy as np
def slope(r, dz, w=4):
    r = np.asarray(r, float); i = np.arange(len(r)); ok = np.isfinite(r); r = np.interp(i, i[ok], r[ok]); return r, np.gradient(np.convolve(np.pad(r, w, 'edge'), np.ones(2 * w + 1) / (2 * w + 1), 'valid'), dz)
def fit(z, r, rp, X, Y, use):
    a = z + r * rp; k = use & np.isfinite(X) & np.isfinite(Y) & (np.abs(rp) < 1.2)
    for _ in range(12):
        A = np.c_[np.ones(k.sum()), a[k]]; px, py = [np.linalg.lstsq(A, q[k], rcond=None)[0] for q in (X, Y)]
        e = np.hypot(X - px[0] - px[1] * a, Y - py[0] - py[1] * a); k = use & np.isfinite(e) & (np.abs(rp) < 1.2) & (e < max(.02, 3 * np.median(e[k])))
    return px[0] + px[1] * a, py[0] + py[1] * a, np.degrees(np.hypot(px[1], py[1])), e, k
