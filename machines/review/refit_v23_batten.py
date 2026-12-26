"""Batten + corner blocks (P5, 4:1) on the re-framed outlines of Vase-2 and Vase-3, same model as batten/batten_blocks.py. rms/max um.  > refit_v23_batten.txt"""
import os
H = os.path.dirname(os.path.abspath(__file__)); ns = {}
exec(open(H + '/../batten/batten_blocks.py').read().split("L=['Batten")[0], ns)
print(__doc__)
for n in ('Vase-2', 'Vase-2r', 'Vase-3', 'Vase-3r'):
    O = ns['load'](n); print(f'{n:8s} {len(O)} points, height {O[:,1].max()-O[:,1].min():.1f} mm | ' + ' | '.join('Rmin %2d: %3.0f/%3.0f um, %d blocks, %d pegs' % (r, *ns['run'](O, r)) for r in (5, 10, 15, 25, 40)))
