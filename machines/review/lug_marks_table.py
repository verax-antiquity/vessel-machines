"""Table of lug_marks.py results. * = outside the 5-95 % range of the same scan's own control on open wall."""
import json, glob, os, sys, numpy as np
D = sys.argv[1]; T = [open(os.path.dirname(os.path.abspath(__file__)) + '/lug_marks.py').read().split('"""')[1], '', f"{'scan':20s}{'groove um, each side (control)':>58s}   {'overrun below | above (control)':>62s}   lines beside (control) | handle side"]
r = lambda v: (np.percentile(v, 5), np.percentile(v, 95)) if len(v) > 5 else (np.nan, np.nan); s = lambda v, q, f='%.0f': '-' if v is None or v != v else (f % v) + ('*' if v < q[0] or v > q[1] else '')
for p in sorted(glob.glob(D + '/*_lm.json')):
    d = json.load(open(p)); S, C = d['sides'], d['ctl']
    if not S: continue
    g, o, l = r(C['groove']), r(C['over']), r([x for x in C['lines'] if x == x])
    T.append(f"{d['name']:20s}" + (' '.join(s(q.get('groove'), g) for q in S) + f' ({g[0]:.0f}..{g[1]:.0f})').rjust(58) + '   ' + (' '.join(s(q['over'][0], o) for q in S) + ' | ' + ' '.join(s(q['over'][1], o) for q in S) + f' ({o[0]:.0f}..{o[1]:.0f})').rjust(62) + '   ' + ' '.join(s(q.get('lines'), l, '%.2f') for q in S) + f' ({l[0]:.2f}..{l[1]:.2f}) | ' + ' '.join(s(q.get('side'), (0, 1), '%.2f') for q in S))
open(os.path.dirname(os.path.abspath(__file__)) + '/lug_marks.txt', 'w').write('\n'.join(T) + '\n'); print('\n'.join(T[2:]))
