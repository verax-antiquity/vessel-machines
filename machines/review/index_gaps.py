"""Review fix: a 360-hole index plate laid out by hand. Holes are stepped round with dividers (each step's
error sd e), then the closure error is shared out by trial (the classic correction: the gap left at the end
is spread evenly). 1000 plates per case. Report the largest spacing error between neighbouring holes and
the largest position error, in degrees, and what they do to a jar 60 mm in radius cut with a 10 mm-radius
tool: the scallop left between two passes with a gap g is about (R g)^2 / (8 r_tool)."""
import numpy as np, os
H = os.path.dirname(os.path.abspath(__file__)); g = np.random.default_rng(0)
R, rt, N = 60.0, 10.0, 360; nom = 2*np.pi/N
L = ['plate radius 150 mm; divider step error sd (mm on the plate) -> worst neighbour gap, worst position, extra scallop on the jar']
for e in (0.01, 0.02, 0.05, 0.1):
    gap, pos, sc = [], [], []
    for _ in range(1000):
        st = nom + g.normal(0, e/150, N); st -= (st.sum() - 2*np.pi) / N   # trial correction: closure shared out
        a = np.cumsum(st); gap.append(np.abs(st - nom).max()); pos.append(np.abs(a - nom*np.arange(1, N+1)).max())
        sc.append(((R*st.max())**2 - (R*nom)**2) / (8*rt) * 1000)
    q = lambda x: np.percentile(x, [50, 95])
    L.append(f'  sd {e:4.2f} mm: gap error {np.degrees(q(gap)[0]):.3f}/{np.degrees(q(gap)[1]):.3f} deg (median/95%), '
             f'position {np.degrees(q(pos)[0]):.2f}/{np.degrees(q(pos)[1]):.2f} deg, extra scallop {q(sc)[0]:.2f}/{q(sc)[1]:.2f} um')
L += ['On a round jar an error in position only turns the pattern, which does not change the shape.',
      'A gap changes the scallop between passes, and the scallop is lapped off afterwards, so the plate',
      'need not be exact: dividers and one closing correction are enough.']
print('\n'.join(L)); open(os.path.join(H, 'index_gaps.txt'), 'w').write('\n'.join(L) + '\n')
