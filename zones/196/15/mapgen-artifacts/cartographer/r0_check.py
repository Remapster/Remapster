"""r0 of 2026-12-31: the three remarks of 2026-12-30, on out/drawing.svg as committed."""
import re, subprocess, sys
from shapely.geometry import Polygon, LineString, Point
CUT = int(sys.argv[1]) if len(sys.argv) > 1 else 810   # y where the way past begins
s = subprocess.run(['git', 'show', '478bb98:out/drawing.svg'], capture_output=True, text=True, check=True).stdout
def get(i): return re.search(rf'<path id="{re.escape(i)}"[^>]* d="([^"]*)"', s).group(1)
def put(i, d):
    global s
    s, n = re.subn(rf'(<path id="{re.escape(i)}"[^>]* d=")[^"]*"', lambda m: m.group(1) + d + '"', s); assert n == 1, i
def drop(i):
    global s
    s, n = re.subn(rf'<path id="{re.escape(i)}"[^>]*/>\n', '', s); assert n == 1, i
def pts(d): return [tuple(map(int, p)) for p in re.findall(r'(-?\d+),(-?\d+)', d)]
def dd(p, z=False): return 'M' + ' L'.join(f'{x},{y}' for x, y in p) + (' Z' if z else '')
def insert(ring, p, closed):
    """p as a vertex of the line, on its nearest segment"""
    if p in ring: return ring
    n = len(ring); best = min(range(n if closed else n - 1), key=lambda i: LineString([ring[i], ring[(i + 1) % n]]).distance(Point(p)))
    dist = LineString([ring[best], ring[(best + 1) % n]]).distance(Point(p))
    assert dist < 1.6, (p, dist)
    return ring[:best + 1] + [p] + ring[best + 1:]
rings = [pts(x) for x in get('floor-1').split('Z') if x.strip()]
walls = {i: pts(get(i)) for i in re.findall(r'<path id="(wall-[^"]*)" class="rm-s-wall" data-layer="walls"', s)}
def near(lines, p, closed):
    f = lambda q: LineString(q + q[:1] if closed else q).distance(Point(p))
    k = min(lines, key=lambda k: f(lines[k])); return k
def splice(line):
    """the ledge takes the place of the wall in the floor's edge; both ends become points of floor and wall"""
    a, b = line[0], line[-1]
    R = dict(enumerate(rings)); k = near(R, a, True); assert k == near(R, b, True)
    r = insert(insert(rings[k], a, True), b, True)
    for p in (a, b):
        w = near(walls, p, False)
        if p not in walls[w]: walls[w] = insert(walls[w], p, False); put(w, dd(walls[w]))
    i, j = r.index(a), r.index(b)
    r = r[i:] + r[:i]; j = r.index(b)
    one, two = r[:j + 1], r[j:] + [a]                 # a..b and b..a
    short, keep = (one, two) if LineString(one).length < LineString(two).length else (two, one)
    if keep is two: new = line + two[1:-1]            # a ledge b, then on to a
    else: new = one + line[::-1][1:-1]
    cut = Polygon(short + (line[::-1] if short is one else line)[1:-1])
    print(line, 'ring', k, 'cut', round(cut.area), 'valid', Polygon(new).is_valid)
    rings[k] = new
# shelf-outlines-closed
ENDS = {'ledge-7': (811,667), 'ledge-8': (790,806), 'ledge-9': (731,746), 'ledge-10': (869,726), 'ledge-5': (1193,730),
        'ledge-6': (1174,870), 'ledge-11': (811,923), 'ledge-13': (730,1002), 'ledge-14': (730,1046), 'ledge-12': (811,1125), 'ledge-15': (1253,1002)}
for i, e in ENDS.items():
    l = pts(get(i)) + [e]
    # the line's end is put on the wall where the wall runs a px beside it
    put(i, dd(l)); splice(l)
# hall-raised-ground-paper
splice([(935,810)] + pts(get('ledge-t787be')))
splice([(1050,810)] + pts(get('ledge-t728ce')))
for i in ('ledge-1', 'ledge-td78a2'): splice(pts(get(i)))
splice([(936,908), (947,904), (947,928)])
rings += [pts(get('ledge-t0b6b5')), pts(get('ledge-tefca8'))]
drop('floor-3'); drop('floor-4')
# north-ways-bend
W1 = [(948,810), (948,794), (938,790), (928,784), (923,773), (923,760)]
W2 = [(960,810), (960,786), (944,780), (937,776), (934,770), (934,760)]
m = lambda l: [(1984 - x, y) for x, y in l]
ways = [(W1, W2), ([(986,810), (986,760)], [(998,810), (998,760)]), (m(W2), m(W1))]
def at(l, y):
    for i in range(len(l) - 1):
        if l[i][1] >= y >= l[i + 1][1]:
            (x0, y0), (x1, y1) = l[i], l[i + 1]
            return i, (round(x0 + (x1 - x0) * (y0 - y) / (y0 - y1)), y)
ctx = ''; deck = Polygon(pts(get('floor-2'))); from shapely.ops import unary_union
holes = []
for k, (a, b) in enumerate(ways):
    f, w = f'floor-{16 + k}', (f'wall-{93 + 2 * k}', f'wall-{94 + 2 * k}')
    ia, pa = at(a, CUT); ib, pb = at(b, CUT)
    if CUT < 810:
        na, nb = a[:ia + 1] + ([pa] if pa != a[ia] else []), b[:ib + 1] + ([pb] if pb != b[ib] else [])
        put(f, dd(na + nb[::-1], True)); put(w[0], dd(na)); put(w[1], dd(nb))
    else:
        drop(f); drop(w[0]); drop(w[1])
    fa, fb = [pa] + a[ia + 1:], [pb] + b[ib + 1:]
    holes.append(Polygon(fa + fb[::-1]))
    ctx += f'<path id="floor-{19 + k}" class="rm-f-paper" data-layer="context" data-covered="yes" d="{dd(fa + fb[::-1], True)}"/>\n'
HOLED = len(sys.argv) > 2
if HOLED:
    rest = deck.difference(unary_union(holes))
    geo = list(getattr(rest, 'geoms', [rest]))
    put('floor-2', ' '.join(dd([(round(x), round(y)) for x, y in g.exterior.coords[:-1]], True) for g in geo))
put('floor-1', ' '.join(dd(r, True) for r in rings))
if HOLED: # floor-1 lies under the deck as well: it ends at the deck's front
    r = pts(get('floor-1').split('Z')[0]); 
i = s.rindex('</g>'); s = s[:i] + ctx + s[i:]
open('scratch/regen.svg', 'w', newline='\n').write(s)
