"""Cliff lines of Parradamo Tor (remark tor-cliff-lines): thin filled ribbons along the edges of the floor pieces,
wholly inside the bare gaps between them, so that no ledge gets narrower. Rewrites the shapes cliff-* in out/decor.svg."""
import sys, re; sys.path.insert(0, 'scratch')
from tor import *
W = float(sys.argv[1]) if len(sys.argv) > 1 else .5
tor = unary_union(list(load().values()))
F = unary_union([g for _, g in all_floor()])
env = tor.buffer(12).envelope
gaps = [g for g in getattr(env.difference(F), 'geoms', []) if g.area > .01]
# cliffs: the gaps that touch the Tor's own floor
gaps = [g for g in gaps if g.distance(tor) < .01]
# standing rocks beside the Tor have the cartographer's wall line round them: no cliff there
src = open('drawing.svg').read()
rocks = []
for t in re.findall(r'<path [^>]*data-layer="walls"[^>]*>', src):
    p = [tuple(map(float, a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)', re.search(r' d="([^"]*)"', t)[1])]
    if 'Z' in t and len(p) > 2: rocks.append(Polygon(p).buffer(0))
rocks = unary_union(rocks).buffer(.3)
print('rocks left out', [[round(v) for v in g.bounds] for g in gaps if g.intersection(rocks).area > .6 * g.area])
gaps = [g for g in gaps if g.intersection(rocks).area <= .6 * g.area]
# finding F006: single chips of a few px on open floor (steps of 1 yalm or less) and specks under 1 px are no cliffs
gaps = [g for g in gaps if g.area > 5]
def d(poly):
    out = ''
    for r in [poly.exterior, *poly.interiors]:
        out += 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in r.coords[:-1]) + ' Z '
    return out.strip()
shapes = []
for g in sorted(gaps, key=lambda g: -g.area):
    rib = g.difference(g.buffer(-W, join_style=2)).simplify(.02)
    parts = [p for p in getattr(rib, 'geoms', [rib]) if p.geom_type == 'Polygon' and p.area > .005]
    if parts: shapes.append((g, ' '.join(d(p) for p in parts)))
faces = [q for g, _ in shapes for q in [g.simplify(.02)]]
txt = '<path id="cliff-faces" class="rm-f-rock" fill-rule="evenodd" data-layer="decorations" d="' + ' '.join(d(q) for q in faces) + '"/>\n'
txt += ''.join(f'<path id="cliff-{i}" class="rm-f-ink" fill-rule="evenodd" data-layer="decorations" d="{x}"/>\n' for i, (_, x) in enumerate(shapes, 1))
s = open('out/decor.svg').read()
s = re.sub(r'<path id="cliff-(?:\d+|faces)"[^>]*/>\n', '', s)
m = re.search(r'<g id="parradamo-tor"[^>]*?(/?)>\n?', s)
if m[1]: s = s[:m.start()] + m[0].rstrip().replace('/>', '>') + '\n' + txt + '</g>\n' + s[m.end():]
else: s = s[:m.end()] + ('' if m[0].endswith('\n') else '\n') + txt + s[m.end():]
open('out/decor.svg', 'w').write(s)
print(len(shapes), 'gaps', len(txt), 'bytes;', [([round(v) for v in g.bounds], round(g.area, 1)) for g, _ in shapes])
