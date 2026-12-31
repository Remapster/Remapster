"""r0 of 2026-12-31: the three remarks of 2026-12-30, on out/drawing.svg as committed."""
import re, subprocess, sys
from shapely.geometry import Polygon, LineString, Point
END = int(sys.argv[1])   # y where the ways past the deck end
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
CLOSED = {i for i in walls if get(i).strip().endswith('Z')}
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
        if p not in walls[w]: walls[w] = insert(walls[w], p, w in CLOSED); put(w, dd(walls[w], w in CLOSED))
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
area = lambda q: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))
for i in ('ledge-t0b6b5', 'ledge-tefca8'):
    q = pts(get(i)); rings.append(q if area(q) * area(rings[0]) < 0 else q[::-1])
drop('floor-3'); drop('floor-4')
# north-ways-bend: under the deck up to its north wall; past the wall in context, where compose dashes and fades it
m = lambda l: [(1984 - x, y) for x, y in l]
IN1, IN2 = [(948,810), (948,794), (938,790), (933,788)], [(960,810), (960,786), (944,780), (941,778)]
OUT1, OUT2 = [(933,788), (928,784), (923,773), (923,END)], [(941,778), (937,776), (934,770), (934,END)]
put('floor-16', dd(IN1 + IN2[::-1], True)); put('wall-93', dd(IN1)); put('wall-94', dd(IN2))
put('floor-17', dd([(986,810), (986,775), (998,775), (998,810)], True)); put('wall-95', 'M986,810 L986,775'); put('wall-96', 'M998,810 L998,775')
put('floor-18', dd(m(IN2) + m(IN1)[::-1], True)); put('wall-97', dd(m(IN2))); put('wall-98', dd(m(IN1)))
ctx = ''
for k, q in enumerate([OUT1 + OUT2[::-1], [(986,775), (986,END), (998,END), (998,775)], m(OUT2) + m(OUT1)[::-1]], 19):
    ctx += f'<path id="floor-{k}" class="rm-f-paper" data-layer="context" data-covered="yes" d="{dd(q, True)}"/>\n'
put('floor-1', ' '.join(dd(r, True) for r in rings))
i = s.rindex('</g>'); s = s[:i] + ctx + s[i:]
open('out/drawing.svg', 'w', newline='\n').write(s)
