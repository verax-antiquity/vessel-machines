"""Paper versions of the machine drawings: crop to the machine, drop the small print and numbered callouts,
keep or add a few large labels. Writes <name>_paper.svg next to each full drawing."""
import re, sys
CFG = {
 'P5_batten': dict(box=(20, 100, 1540, 855), keep=['tool'], add=[
     (1195, 136, 'corner blocks', 'end'), (1180, 500, 'stylus', 'end'), (1330, 640, 'pegs + thin strip'),
     (1335, 300, 'handle: by hand'), (1025, 840, 'drawing board, outline drawn 4×'), (60, 645, 'fixed pivot'),
     (560, 545, '4:1 pantograph'), (445, 748, 'index plate')]),
 'P4_peg_board': dict(box=(20, 95, 1680, 790), keep=['carriage', 'crank', 'R discs', 'Z discs', 'H discs', 'PROGRAMME BOARD', 'radius rod', 'height rod'],
     add=[(110, 775, 'turntable + index plate')]),
 'P6_arc_knob': dict(box=(20, 95, 1680, 805), keep=[], add=[
     (110, 738, 'board: 8 arms on fixed pivots'), (790, 205, 'height stops'), (110, 790, 'tool path: a chain of arcs'),
     (1240, 425, 'one arm: 3 knobs'), (1240, 460, '(across, up, length)'), (1250, 500, 'jar, cut at 1/4 via pantograph')]),
}
def simplify(name, box, keep, add):
    s = open(name + '.svg').read()
    s = re.sub(r'<circle[^>]*r="10(\.0)?"[^>]*#c0392b[^>]*/>', '', s)               # callout rings
    def tx(m):
        t = m.group(0); body = re.sub('<[^>]+>', '', t)
        if re.fullmatch(r'\s*\d+\s*', body): return ''                               # callout numbers
        hit = next((k for k in keep if body.strip().startswith(k)), None)
        if not hit: return ''
        short = body.split(':')[0].split('(')[0].strip()
        t = re.sub(r'font-size="[\d.]+"', 'font-size="24"', t); t = re.sub(r'fill="#[0-9a-fA-F]+"', 'fill="#111"', t, count=1)
        return re.sub(r'>[^<]*</text>', '>' + short + '</text>', t)
    s = re.sub(r'<text[^>]*>[^<]*</text>', tx, s)
    s = re.sub(r'<line[^>]*stroke="#c0392b"[^>]*stroke-width="1(\.0)?"[^>]*/>', '', s)  # callout leaders
    x0, y0, x1, y1 = box
    s = s.replace('<rect width="100%" height="100%"', f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"', 1)
    s = re.sub(r'width="\d+" height="\d+" viewBox="[^"]*"', f'width="{x1-x0}" height="{y1-y0}" viewBox="{x0} {y0} {x1-x0} {y1-y0}"', s, count=1)
    lab = ''.join(f'<text x="{x}" y="{y}" text-anchor="{(a[0] if a else "start")}" font-size="24" fill="#111" font-weight="600" paint-order="stroke" stroke="#fbfaf7" stroke-width="5">{t}</text>' for x, y, t, *a in add)
    s = s.replace('</svg>', lab + '</svg>')
    open(name + '_paper.svg', 'w').write(s)
for n, c in CFG.items():
    if len(sys.argv) < 2 or n in sys.argv[1:]: simplify(n, **c)
