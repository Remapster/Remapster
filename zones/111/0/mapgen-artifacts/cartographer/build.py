"""Build out/drawing.svg: the floor outline from walkable.geojson, the cliffs from the traced lines."""
import json, math, re
from shapely.geometry import shape, box, Polygon, LineString, Point
from shapely.ops import unary_union

W = {}
for m in re.finditer(r'id="(wall-t[0-9a-f]+)"[^>]* d="([^"]*)"', open('walls.svg').read()):
    pts = [tuple(map(int, p)) for p in re.findall(r'(-?\d+),(-?\d+)', m[2])]
    W[m[1]] = pts
feats = json.load(open('walkable.geojson'))['features']
base = shape(feats[0]['geometry'])
F = Polygon(base.exterior).buffer(4, join_style=2).buffer(-4, join_style=2)

# the gate of Fei'Yin: a straight built wall at y 585; the corridor behind it is drawn by itself
F = F.difference(box(1100, 480, 1400, 585))
# the towers' stairs run under the ground: no notch in the cliffs for them
F = unary_union([F, box(746,887,758,899), box(1066,1308,1078,1321), box(1090,886,1114,895)])
F = max(F.geoms, key=lambda g: g.area) if F.geom_type != 'Polygon' else F
F = F.buffer(-1.6).buffer(3.2).buffer(-1.6)          # nooks and spits under 1.5 yalm go
F = max(F.geoms, key=lambda g: g.area) if F.geom_type != 'Polygon' else F
F = Polygon(F.exterior)

ring = LineString(F.exterior.coords)
P = ring.project

def rnd(p): return (int(round(p[0])), int(round(p[1])))
def simp(pts, tol=1.0):
    out = [rnd(p) for p in LineString(pts).simplify(tol).coords]
    return [p for i, p in enumerate(out) if i == 0 or p != out[i-1]]

# ---- cliffs inside the floor: traced lines, joined and cleaned; True = that end lies on the outer ring
T = lambda i, a=0, b=None, rev=False: (W['wall-t'+i][a:b][::-1] if rev else W['wall-t'+i][a:b])
cl = {}
cl['f5afb'] = ([*T('f5afb', 6, 37), (890,1109), (886,1098), (885,1091), (882,1072), (880,1064), (883,1057), (885,1051)], 1, 0)
cl['91947'] = ([*T('91947', 4)], 1, 0)
cl['f8969'] = ([*T('f8969')][::-1], 1, 0)
cl['e015f'] = ([(829,1142), (837,1141), (845,1146), (844,1158), (849,1163), *T('e015f', 1), (1015,958), (1012,953), (1003,950), (994,949), (976,945), (970,944), (964,946), (955,949)], 1, 0)
dc = T('dcf55')[::-1]
cl['dcf55'] = ([p for p in dc if p[0] <= 1086 or p[1] > 930] + [(977,1128), (979,1120), (981,1115)], 1, 0)
cl['7577b'] = ([(867,1174), *T('7577b', 1)], 0, 0)
cl['257f8'] = ([(1077,895), *T('257f8', rev=True)], 0, 0)
cl['014c8'] = ([(1083,1013), (1091,1010), (1104,1009), (1122,1013), (1135,1013), *T('014c8', 11 if False else 7, None, True)], 0, 1)
n = [(1207,824), (1207,833), (1210,842), (1205,853), (1205,867), (1195,871), (1176,875), (1171,880), (1160,894), (1162,913),
     (1145,920), (1141,923), (1144,937), (1162,941), (1172,954), (1172,960), (1176,968), *T('57da4', 1, -2, True)[0:0]]
n += T('57da4', rev=True)[2:] + [(1196,1071), (1204,1083)] + T('35c7a', rev=True)
n += [(1132,1161), (1123,1163), (1105,1166), (1094,1168), (1083,1163)]
cl['963b3'] = (n, 1, 0)
af = T('af2fe')
cl['af2fe'] = (af[17:], 1, 0)
cl['1203b'] = ([*T('1203b', rev=True)][::-1][::-1] , 0, 1)
cl['1203b'] = ([(1323,773), (1325,768), (1328,760), *T('1203b')], 0, 1)
cl['66705'] = ([*T('66705', 2)], 1, 0)

lines = {}
marks = []                       # places on the ring where a cliff ends
for k, (pts, a, b) in cl.items():
    pts = [tuple(p) for p in pts]
    for on, idx in ((a, 0), (b, -1)):
        if on:
            q = ring.interpolate(P(Point(pts[idx])))
            print(k, pts[idx], 'to ring', rnd(q.coords[0]), round(q.distance(Point(pts[idx])), 1))
            r = rnd(q.coords[0])
            if idx == 0: pts = [r] + [p for p in pts if p != r]
            else: pts = [p for p in pts if p != r] + [r]
            marks.append((P(q), r))
    lines['wall-t'+k] = simp(pts, 0.9)

# ---- the outer ring, cut where cliffs end, at the exits and at the ends of covered ways
def cross(line):                 # both crossings of the ring by a short line over a way
    x = ring.intersection(LineString(line))
    ps = sorted(getattr(x, 'geoms', [x]), key=lambda p: (p.y, p.x))
    ps = [ps[0], ps[-1]]
    return [(P(p), rnd(p.coords[0])) for p in ps]
cuts = {
    'xar': cross([(822,796), (822,832)]),
    'ran-mouth': cross([(680,1345), (680,1375)]),
    'ran-exit': cross([(590,1310), (590,1340)]),
    'bat-mouth': cross([(1050,1430), (1090,1430)]),
    'bat-exit': cross([(1020,1550), (1060,1550)]),
}
print(cuts)
corner = [(P(Point(p)), rnd(ring.interpolate(P(Point(p))).coords[0])) for p in [(1169,585), (1318,585), (1354,982), (1386,1193)]]
allm = sorted(set(marks + corner + [c for v in cuts.values() for c in v]))
L = ring.length
segs = []
for i, (s, p) in enumerate(allm):
    e, q = allm[(i+1) % len(allm)]
    if e <= s: e += L
    n_ = max(2, int((e-s)/0.4))
    raw = [ring.interpolate((s + (e-s)*j/n_) % L).coords[0] for j in range(n_+1)]
    raw[0], raw[-1] = p, q
    if abs(p[1]-586) < 3 and abs(q[1]-586) < 3: raw = [p, q]     # the gate, one straight wall
    mid = ring.interpolate(((s+e)/2) % L)
    segs.append((simp(raw, 1.4), (round(mid.x), round(mid.y))))

def is_in(pt, b): return b[0] <= pt[0] <= b[2] and b[1] <= pt[1] <= b[3]
main, trail, ctx = [], [], []
ringpts = []
gate = None
for pts, mid in segs:
    ringpts += pts[:-1]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    if max(ys) <= 588 and max(xs)-min(xs) > 100: gate = pts; continue
    if mid[0] < 800 and max(xs) <= 823 and max(ys) < 835: ctx.append(('xar', pts)); continue
    if max(xs) <= 591 and mid[1] > 1300: ctx.append(('ran', pts)); continue
    if min(ys) >= 1549: ctx.append(('bat', pts)); continue
    if max(xs) <= 681 and mid[1] > 1300: trail.append(('ran', pts)); continue
    if min(ys) >= 1429: trail.append(('bat', pts)); continue
    main.append(pts)
print([ (p[0],p[-1],len(p)) for p,m in segs if min(q[1] for q in p)<640])
print('gate', gate, 'main', len(main), 'trail', len(trail), 'ctx', len(ctx))
whole = Polygon(ringpts)
print('valid', whole.is_valid, whole.area, F.area, len(ringpts))

def way(name, kind):
    g = [pts for n, pts in kind if n == name]
    return g
def polys(kind, name):
    g = way(name, kind)
    if len(g) == 1: return Polygon(g[0])
    a, b = g
    if math.dist(a[-1], b[0]) > math.dist(a[-1], b[-1]): b = b[::-1]
    return Polygon(a + b)
parts = {(k, n): polys(kd, n) for k, kd, n in (('ctx', ctx, 'xar'), ('ctx', ctx, 'ran'), ('ctx', ctx, 'bat'), ('trail', trail, 'ran'), ('trail', trail, 'bat'))}
for k, v in parts.items(): print(k, v.is_valid, v.area, v.bounds)
# the field: the ring without the ways; the cut lines are shared points, so plain vertex lists do
drop = [p for kd in (ctx, trail) for n, pts in kd for p in pts[1:-1]]
fieldpts = []
for pts, mid in segs:
    if any(pts is q for kd in (ctx, trail) for n, q in kd):
        continue
    fieldpts += pts if not fieldpts or fieldpts[-1] != pts[0] else pts[1:]
out = []
for p in fieldpts:
    if not out or out[-1] != p: out.append(p)
if out[0] == out[-1]: out.pop()
field = Polygon(out)
if not field.is_valid:
    from shapely.validation import explain_validity
    print('FIELD', explain_validity(field))

# ---- pits
pits = {}
for name, bb in (('pit-north', (1222,835,1242,858)), ('pit-middle', (1030,1091,1050,1114)), ('pit-south', (934,1315,954,1338))):
    i = max((Polygon(r) for r in base.interiors), key=lambda r: r.intersection(box(*bb)).area)
    pits[name] = simp(i.exterior.coords, 1.0)[:-1]
feet = {}
for name, x in (('foot-1', 1226), ('foot-2', 1270)):      # the gate's two great legs
    feet[name] = [(x-4,599), (x-2,597), (x+2,597), (x+4,599), (x+4,603), (x+2,605), (x-2,605), (x-4,603)]
print(pits); print(feet)

# ---- write
def d(pts, close=False): return 'M' + ' L'.join(f'{x},{y}' for x, y in pts) + (' Z' if close else '')
G = {}
N = {'floor': 1, 'wall': 0}
def put(area, layer, cls, id_, dd, extra=''):
    if not re.fullmatch(r'(wall|ledge)-t[0-9a-f]+|floor-1', id_):
        k = 'floor' if layer in ('floor-L0', 'context', 'interiors') else 'wall'
        N[k] += 1; print(id_, '=', f'{k}-{N[k]}'); id_ = f'{k}-{N[k]}'
    G.setdefault(area, []).append(f'<path id="{id_}" data-layer="{layer}" class="{cls}"{extra} d="{dd}"/>')
holes = ' '.join(d(p, True) for p in [*pits.values(), *feet.values()])
put('glacier', 'floor-L0', 'rm-f-floor_field', 'floor-1', d(out, True) + ' ' + holes, ' fill-rule="evenodd"')
for (k, n), pg in parts.items():
    area = {'xar': 'way-xarcabard', 'ran': 'way-ranguemont', 'bat': 'way-batallia'}[n]
    pts = [rnd(p) for p in pg.exterior.coords][:-1]
    if k == 'ctx': put(area, 'context', 'rm-f-floor_field' if n == 'xar' else 'rm-f-paper', f'floor-context-{n}', d(pts, True))
    else: put(area, 'floor-L0', 'rm-f-paper', f'floor-tunnel-{n}', d(pts, True))
for n, pts in trail:
    k = sum(1 for g in G[{'ran': 'way-ranguemont', 'bat': 'way-batallia'}[n]] if 'trail' in g) + 1
    put({'ran': 'way-ranguemont', 'bat': 'way-batallia'}[n], 'walls', 'rm-s-trail', f'trail-{n}-{k}', d(simp(pts, 1.4)))
# corridor and gate of Fei'Yin
gy = gate[0][1]
put('feiyin-gate', 'floor-L0', 'rm-f-floor_built', 'floor-feiyin-gate', d([(1240,gy), (1240,567), (1257,567), (1257,gy)], True))
put('feiyin-gate', 'context', 'rm-f-floor_built', 'floor-context-feiyin', d([(1240,567), (1240,532), (1257,532), (1257,567)], True))
gx0, gx1 = sorted((gate[0], gate[-1]))
put('feiyin-gate', 'walls', 'rm-s-wall_built', 'wall-tc509c', d([gx0, (1240,gy), (1240,567)]))
put('feiyin-gate', 'walls', 'rm-s-wall_built', 'wall-tb7650', d([gx1, (1257,gy), (1257,567)]))
for (n, p), i in zip(feet.items(), ('wall-t86f1c', 'wall-t6a5dc')):
    put('feiyin-gate', 'walls', 'rm-s-wall_built', i, d(p, True))
for (n, p), i in zip(pits.items(), ('wall-t15ed2', 'wall-tc261f', 'wall-t515f1')):
    put('glacier', 'walls', 'rm-s-wall', i, d(p, True))
for i, p in lines.items(): put('glacier', 'walls', 'rm-s-wall', i.replace('wall-t', 'ledge-t'), d(p))
# outer walls take the id of the longest traced line that runs along them
used = {'wall-t' + k for k in cl} | {'wall-tc509c', 'wall-tb7650'}
num = 1
for pts in main:
    ln = LineString(pts).buffer(3)
    best = max(((LineString(w).intersection(ln).length, i) for i, w in W.items() if len(w) > 1 and i not in used), default=(0, ''))
    if best[0] > 10: i = best[1]; used.add(i)
    else: i = 'new-wall'
    put('glacier', 'walls', 'rm-s-wall', i, d(pts))
    print(i, pts[0], pts[-1], len(pts), round(LineString(pts).length))
# ground beside and behind the gate that nobody reaches (F-03); one area, as on the game map
g0, g1 = sorted((gate[0], gate[-1]))
outer = [g0, (1174,574), (1181,567), (1196,563), (1206,551), (1206,541), (1203,534), (1208,520), (1206,510), (1213,502), (1225,499),
         (1239,505), (1258,499), (1271,505), (1283,503), (1290,510), (1293,521), (1287,536), (1294,556), (1302,563), (1314,566), (1322,575), g1]
gy = g0[1]
notch = [(1263,gy), (1263,526), (1234,526), (1234,gy)]     # bare paper round the corridor, so that its way fades out
put('feiyin-gate', 'floor-L0', 'rm-f-floor_field', 'floor-unreached', d(outer + notch, True))
put('feiyin-gate', 'walls', 'rm-s-wall', 'new-wall', d(outer), ' data-unreached="1"')
# the coast north and south of the floor: the data's shore as far as it shows, the game map's line past it
shore_n = [corner[2][1], (1355,960), (1354,938), (1358,917), (1366,910), (1381,906), (1387,899), (1386,886), (1390,878), (1388,864)]
gm_n = [(1396,858), (1392,827), (1393,790), (1407,770), (1410,740), (1419,710), (1427,660), (1447,625), (1461,590), (1465,570), (1482,552), (1502,522)]
shore_s = [corner[3][1], (1388,1212), (1387,1235), (1388,1250), (1392,1260), (1400,1267), (1413,1270), (1419,1278), (1422,1294), (1418,1303), (1418,1314),
           (1413,1322), (1397,1327), (1389,1335), (1386,1344)]
gm_s = [(1396,1362), (1415,1385), (1428,1410), (1439,1436), (1446,1456)]
put('coast', 'walls', 'rm-s-wall', 'coast-north', d(shore_n + gm_n))
put('coast', 'walls', 'rm-s-wall', 'coast-south', d(shore_s + gm_s))
# towers: round room, porch, covered stairs to the zone line
D = {'n': (0,-1), 's': (0,1), 'w': (-1,0)}
R = 9
for name, cx, cy, s in (('northwest',752,912,'n'), ('north',1104,912,'n'), ('middle',1008,1072,'n'), ('southwest',880,1200,'w'), ('east',1232,1040,'w'), ('south',1072,1296,'s')):
    ux, uy = D[s]; vx, vy = -uy, ux
    def q(a, b): return (cx + a*ux + b*vx, cy + a*uy + b*vy)      # a: toward the stairs, b: across
    area = 'tower-' + name
    half = [(9,3), (7,6), (3,9), (-3,9), (-7,6), (-9,3), (-13,3)]
    a_ = [q(a, b) for a, b in half]; b_ = [q(a, -b) for a, b in half]
    put(area, 'floor-L0', 'rm-f-floor_built', f'floor-tower-{name}', d(a_ + b_[::-1], True))
    put(area, 'interiors', 'rm-s-room', f'room-tower-{name}', d(a_) + ' ' + d(b_), f' data-sub-area="tower-{name}"')
    put(area, 'floor-L0', 'rm-f-paper', f'floor-stairs-{name}', d([q(9,3), q(17,3), q(17,-3), q(9,-3)], True))
    for k, b in ((1, 3), (2, -3)):
        put(area, 'walls', 'rm-s-trail', f'trail-{name}-{k}', d([q(9,b), q(17,b)]))

names = {'glacier': 'Beaucidine Glacier', 'way-xarcabard': 'Way to Xarcabard', 'way-ranguemont': 'Way to Ranguemont Pass', 'way-batallia': 'Way to Batallia Downs',
         'feiyin-gate': "Gate of Fei'Yin", 'coast': 'Coast'}
src = open('drawing.svg').read()
body = '\n'.join(f'<g id="{a}" data-name="{names.get(a, a.replace("-", " ").capitalize())}">\n' + '\n'.join(v) + '\n</g>' for a, v in G.items())
open('out/drawing.svg', 'w').write(src.replace('</svg>', body + '\n</svg>'))
