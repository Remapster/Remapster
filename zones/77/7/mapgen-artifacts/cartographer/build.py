import re
from pathlib import Path
from shapely.geometry import box, Polygon, LineString
from shapely.ops import unary_union, linemerge
root = Path(__file__).resolve().parent.parent
R = 115  # half a chamber
A = {}   # id: (name, polygon)
def ch(cell, x, y, *extra):
    A['chamber-' + cell.lower().replace('-', '')] = ('Chamber ' + cell, unary_union([box(x-R, y-R, x+R, y+R)] + [box(*e) for e in extra]))
def co(cell, poly, *extra):
    A['corridor-' + cell.lower().replace('-', '')] = ('Corridor ' + cell, unary_union([Polygon(poly)] + [box(*e) for e in extra]))
# chambers with their doorways (26 px wide) up to the corridor's end wall
ch('D-6', 512, 768, (627,755,650,781), (386,755,397,781))
ch('D-10', 512, 1280, (627,1267,650,1293), (386,1267,397,1293))
ch('F-4', 768, 512, (883,499,906,525), (755,627,781,650))
ch('F-12', 768, 1536, (883,1523,906,1549), (755,1398,781,1421))
ch('J-4', 1280, 512, (1142,499,1165,525), (1267,627,1293,650))
ch('J-12', 1280, 1536, (1142,1523,1165,1549), (1267,1398,1293,1421))
ch('H-8', 1024, 1024, (1139,1011,1162,1037), (898,1011,909,1037))
ch('L-8', 1536, 1024, (1398,1011,1421,1037), (1523,886,1549,909), (1523,1139,1549,1162))
rect = lambda a,b,c,d: [(a,b),(c,b),(c,d),(a,d)]
co('H-4', rect(906,464,1142,560)); co('H-12', rect(906,1488,1142,1584)); co('J-8', rect(1162,976,1398,1072))
co('F-6', [(720,650),(816,650),(816,816),(650,816),(650,720),(720,720)])
co('F-10', [(650,1232),(816,1232),(816,1398),(720,1398),(720,1328),(650,1328)])
co('J-6', [(1232,650),(1328,650),(1328,720),(1398,720),(1398,816),(1232,816)], (1398,755,1418,781))
co('L-6', [(1418,720),(1584,720),(1584,886),(1488,886),(1488,816),(1418,816)])
co('J-10', [(1232,1232),(1398,1232),(1398,1328),(1328,1328),(1328,1398),(1232,1398)], (1398,1267,1418,1293))
co('L-10', [(1488,1162),(1584,1162),(1584,1328),(1418,1328),(1418,1232),(1488,1232)])
# the lines of chamber and corridor meet in the middle of the doorway, not at a corner
for c, k, b in [('d6','f6',(639,755,650,781)),('d10','f10',(639,1267,650,1293)),('f4','h4',(895,499,906,525)),('f4','f6',(755,639,781,650)),
    ('f12','h12',(895,1523,906,1549)),('f12','f10',(755,1398,781,1409)),('j4','h4',(1142,499,1153,525)),('j4','j6',(1267,639,1293,650)),
    ('j12','h12',(1142,1523,1153,1549)),('j12','j10',(1267,1398,1293,1409)),('h8','j8',(1151,1011,1162,1037)),('l8','j8',(1398,1011,1409,1037)),
    ('l8','l6',(1523,886,1549,897)),('l8','l10',(1523,1151,1549,1162)),('j6','l6',(1408,755,1418,781)),('j10','l10',(1408,1267,1418,1293))]:
    a = 'corridor-' + c if c in ('j6', 'j10') else 'chamber-' + c
    A[a] = (A[a][0], A[a][1].difference(box(*b)))
    k = 'corridor-' + k
    A[k] = (A[k][0], A[k][1].union(box(*b)))
rim = unary_union([p for _, p in A.values()]).boundary
traced = {}
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"', (root/'walls.svg').read_text()):
    traced[m[1]] = LineString([tuple(map(float, q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+', m[2])])
used, out = set(), []
def pts(c): return ' L'.join(f'{round(x)},{round(y)}' for x, y in c)
for n, (aid, (name, p)) in enumerate(A.items(), 1):
    p = p.simplify(0)
    out.append(f'<g id="{aid}" data-name="{name}">')
    out.append(f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L0" d="M{pts(list(p.exterior.coords)[:-1])} Z"/>')
    g = p.boundary.intersection(rim)
    g = linemerge(g) if g.geom_type != 'LineString' else g
    for l in sorted(getattr(g, 'geoms', [g]), key=lambda l: -l.length):
        l = l.simplify(0)
        near = l.buffer(4)
        best = max((t for t in traced if t not in used), key=lambda t: traced[t].intersection(near).length)
        if traced[best].intersection(near).length < 12: best = None
        used.add(best)
        print(aid, best, round(l.length), pts(l.coords))
        out.append(f'<path id="{best or "auto-"+aid+str(len(out))}" class="rm-s-wall_built" data-layer="walls" d="M{pts(l.coords)}"/>')
    out.append('</g>')
s = (root/'drawing.svg').read_text()
(root/'out/drawing.svg').write_text(s[:s.rindex('</svg>')] + '\n'.join(out) + '\n</svg>\n')
