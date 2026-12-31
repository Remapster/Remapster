"""Apply the six remarks of 2026-12-30 to out/drawing.svg. One time only."""
import json
import re
from pathlib import Path

from shapely.geometry import LineString, Polygon

ROOT = Path(__file__).resolve().parent.parent
F = ROOT / "out/drawing.svg"
s = F.read_text()
remarks = {r["id"]: r["text"] for r in json.loads((ROOT / "cartographer.feedback.json").read_text())["remarks"]}

used = {int(n) for n in re.findall(r'id="(?:wall|floor|ledge)-(\d+)"', s)}
def new(kind):
    n = max(used) + 1
    used.add(n)
    return f"{kind}-{n}"

def line_of(i):
    return re.search(rf'^<path id="{i}" .*$', s, re.M).group(0)
def pts(t):
    return [tuple(map(int, p.split(","))) for p in re.findall(r"-?\d+,-?\d+", t)]
def d_of(i):
    return re.search(r' d="([^"]*)"', line_of(i)).group(1)
def D(p, close=False):
    return "M" + " L".join(f"{x},{y}" for x, y in p) + (" Z" if close else "")
def set_d(i, d):
    global s
    old = line_of(i)
    s = s.replace(old, re.sub(r' d="[^"]*"', f' d="{d}"', old))
def after(i, *new_lines):
    global s
    old = line_of(i)
    s = s.replace(old, "\n".join([old, *new_lines]))
def wall(i, p, pale=False):
    return (f'<path id="{i}" class="rm-s-wall" data-layer="walls"'
            + (' data-unreached="1"' if pale else "") + f' d="{D(p)}"/>')
def pale(i):
    global s
    old = line_of(i)
    s = s.replace(old, old.replace(' d="', ' data-unreached="1" d="'))

# northern-island-unreached, north-neck-step
NECK = [(839, 757), (844, 758), (846, 760), (848, 763), (850, 766), (854, 767), (857, 766)]
for i in ("wall-t36c42", "wall-t7367c", "wall-23"):
    pale(i)
p = pts(d_of("wall-td16c2"))
k = p.index((839, 757))
set_d("wall-td16c2", D(p[k:]))
after("wall-td16c2", wall(new("wall"), p[: k + 1], True), wall(new("ledge"), NECK))
p = pts(d_of("wall-ta5b4d"))
k = p.index((858, 764))
set_d("wall-ta5b4d", D(p[:k] + [(857, 766)]))
after("wall-ta5b4d", wall(new("wall"), [(857, 766)] + p[k:], True))

# east-ledge-end
set_d("ledge-48", D(pts(d_of("ledge-48")) + [(1068, 741), (1072, 741), (1074, 741), (1079, 742)]))

# north-shore-step
after("ledge-48", wall(new("ledge"), [(1070, 657), (1065, 657), (1062, 661), (1059, 666), (1057, 672), (1057, 677),
                                      (1060, 681), (1063, 686), (1064, 694), (1063, 702)]))

# tunnel-shut-at-rock
N = [(1178, 694), (1179, 697), (1181, 699), (1184, 700), (1187, 699), (1189, 697), (1190, 694)]
S = [(1176, 710), (1178, 707), (1181, 705), (1187, 705), (1190, 707), (1191, 710)]
p = pts(d_of("wall-t103a5"))
a, b = p.index((1178, 691)), p.index((1172, 716))
set_d("wall-t103a5", D(p[: a + 1] + N))
after("wall-t103a5", wall(new("wall"), S[:1] + p[b:]))
p = pts(d_of("wall-t7dd66"))
assert p[:2] == [(1191, 699), (1190, 694)]
set_d("wall-t7dd66", D(p[1:]))
p = pts(d_of("wall-t5b65b"))
assert p[-1] == (1191, 699)
set_d("wall-t5b65b", D(p[:-1] + S[::-1]))

rings = [pts(r) for r in d_of("floor-70").split("M") if r.strip()]
def find(seq):
    for ri, r in enumerate(rings):
        for k in range(len(r)):
            if [r[(k + j) % len(r)] for j in range(len(seq))] == seq:
                return ri, k
    raise SystemExit(f"not in floor-70: {seq}")
EAST = [(1191, 716), (1191, 699), (1190, 694)]
ra, ka = find(EAST)
west = [(1178, 691), (1177, 699), (1178, 706), (1172, 716)]
rb, kb = find(west)
print("tunnel sides on rings", ra, rb, "of", len(rings))
r = rings[ra]
n = len(r)
rot = lambda r, k: r[k:] + r[:k]
if ra == rb:
    q = rot(r, ka)                       # q[0]=(1191,716) q[1]=(1191,699) q[2]=(1190,694)
    kb = q.index((1178, 691))
    north = q[2 : kb + 1] + N[:-1]
    south = q[kb + 3 :] + [q[0]] + S[::-1]
    rings[ra : ra + 1] = [south, north]
else:
    q, w = rot(r, ka), rot(rings[rb], kb)
    one = q[2:] + [q[0]] + S[::-1] + w[3:] + [w[0]] + N[:-1]
    rings = [x for i, x in enumerate(rings) if i not in (ra, rb)]
    rings.insert(0, one)
for x in rings:
    g = Polygon(x)
    if not g.is_valid:
        print("ring not valid", x[0], g.bounds)
set_d("floor-70", " ".join(D(x, True) for x in rings))

# neighbour-caves-east
t = remarks["neighbour-caves-east"]
L = {}
for i in range(1, 7):
    m = re.search(rf"Line {i}: ((?:\(\d+,\d+\) ?)+)", t)
    L[i] = pts(m.group(1))
L[6][0] = (814, 1329)                    # the end of wall-7
for i in ("floor-80", "floor-82", "floor-83", "floor-84", "floor-85"):
    s = s.replace(line_of(i) + "\n", "")
loop = L[1] + L[4] + L[3] + L[2]
A = Polygon(loop)
B = Polygon(L[5] + L[6][::-1])
own = Polygon()
for x in rings:
    own = own.symmetric_difference(Polygon(x).buffer(0))
for name, g in (("A", A), ("B", B)):
    print(name, "valid", g.is_valid, "area", g.area, "over own floor", g.intersection(own).area)
json.dump({"loop": loop, "L": L}, open(ROOT / "scratch/caves.json", "w"))
# back from the openings: 5 px off the map's own floor
from shapely.geometry import box
own5 = own.buffer(5, join_style=2)
def trimmed(g):
    c = g.difference(own5)
    parts = sorted(getattr(c, "geoms", [c]), key=lambda x: -x.area)
    print("  parts", [round(x.area) for x in parts])
    c = parts[0]
    out = []
    for x, y in list(c.exterior.coords)[:-1]:
        q = (round(x), round(y))
        if not out or out[-1] != q:
            out.append(q)
    print("  gap to own floor", round(Polygon(out).distance(own), 2), "holes", len(c.interiors), "valid", Polygon(out).is_valid)
    print("  new points", [q for q in out if q not in loop + L[5] + L[6]])
    return out
new_f = [f'<path id="{new("floor")}" class="rm-f-floor_field" data-layer="context" fill-rule="evenodd" d="{D(trimmed(g), True)}"/>' for g in (A, B)]
after("floor-81", *new_f)
s = s.replace("\n</svg>", "\n<g id=\"neighbour-caves\" data-name=\"Neighbouring caves\">\n"
              + "\n".join(wall(new("wall"), L[i], True) for i in range(1, 7)) + "\n</g>\n</svg>")
F.write_text(s)
