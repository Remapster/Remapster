"""r0: the Spire from the front, and the 36 grid pieces of grid-signs-at-edges."""
import re, json, sys
sys.path.insert(0, '.')
fb = {r['id']: r for r in json.load(open('decorator.feedback.json'))['remarks']}
text = fb['grid-signs-at-edges']['text']
st = json.load(open('style/stencils.json')); st = st.get('stencils', st)
# foot edits, where the edge moved or a piece needs it: (x, y) -> (x, y)
MOVE = json.load(open('scratch/moves.json'))
parts = re.split(r'(Floor below, upright:|Floor on the left[^:]*:|Floor above[^:]*:|If the edge)', text)
rot = {'Floor below, upright:': 0}
pieces = []
ang = None
for p in parts:
    if p.startswith('Floor below'): ang = 0
    elif p.startswith('Floor on the left'): ang = 90
    elif p.startswith('Floor above'): ang = 180
    elif p.startswith('If the edge'): break
    elif ang is not None:
        for c, x, y, n, w, m in re.findall(r'([A-O]-\d+) \((\d+), (\d+)\) (\d), (\d+)( m)?', p):
            pieces.append((c, int(x), int(y), int(n), int(w), bool(m), ang))
assert len(pieces) == 36, len(pieces)
def island(x, y):
    # by the nearest island floor boxes of the handoff; the middle island and the big one by hand
    if x < 930 and y < 926: return 'west-island'
    if x > 1184 and y < 760: return 'north-east-island'
    if 960 < x < 1312 and y < 965: return 'middle-island'
    if x < 1100 and y > 960: return 'south-west-island'
    return None
def num(v): return f'{v:.2f}'.rstrip('0').rstrip('.')
out = {}; feet = []
for i, (c, x, y, n, w, m, a) in enumerate(pieces, 1):
    x0, y0 = x, y
    x, y = MOVE.get(f'{x},{y}', [x, y])
    s = st[f'grid-edge-{n}']; k = w / s['size_px'][0]
    ax, ay = s['anchor_px'][0] * k, s['anchor_px'][1] * k
    t = ([f'rotate({a} {x} {y})'] if a else []) + ([f'translate({2*x} 0) scale(-1 1)'] if m else [])
    tr = f' transform="{" ".join(t)}"' if t else ''
    g = island(x, y) or "south-east-island"
    if (x0, y0) in ((1142, 1094), (1088, 1148)): g = 'south-west-island'
    out.setdefault(g, []).append(f'<use id="grid-{i:02d}" data-layer="decorations" href="#rm-grid-edge-{n}" x="{num(x-ax)}" y="{num(y-ay)}" width="{w}" height="{num(s["size_px"][1]*k)}"{tr}/>')
    feet.append((i, c, x, y, n, w, m, a, g))
t = open('out/decor.svg').read()
t = re.sub(r'<(?:path|circle) id="spire-(?:platform|outer|tower|core)"[^>]*/>\n', '', t)
t = re.sub(r'<use id="(?:grid-\d\d|spire)"[^>]*/>\n', '', t)
out['south-east-island'].insert(0, '<use id="spire" data-layer="landmarks" href="#rm-spire" x="1404.5" y="883" width="71" height="85"/>')
for g, ls in out.items():
    t, n = re.subn(rf'(<g id="{g}"[^>]*>\n.*?)(</g>)', lambda mm: mm[1] + '\n'.join(ls) + '\n' + mm[2], t, count=1, flags=re.S)
    assert n == 1, g
open('out/decor.svg', 'w').write(t)
json.dump(feet, open('scratch/feet.json', 'w'))
for f in feet: print(*f)
