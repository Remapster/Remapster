# Rebuilds out/decor.svg from scratch/base.svg (the empty groups of r0): river, roads, hills, trees, city outline.
import json, re
from shapely.geometry import LineString, Polygon, Point
from shapely.ops import unary_union
src = open('scratch/base.svg').read()
dr = open('drawing.svg').read()
def pts(i):
    d = re.search(r'id="%s"[^>]* d="M([^"]*)"' % re.escape(i), dr).group(1)
    return [tuple(map(float, p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+', d)]
def d_of(ps): return 'M' + ' L'.join('%d,%d' % (round(x), round(y)) for x, y in ps) + ' Z'
def path_of(g):
    out = []
    for q in (g.geoms if hasattr(g, 'geoms') else [g]):
        for r in [q.exterior, *q.interiors]: out.append(d_of(list(r.coords)[:-1]))
    return ' '.join(out)
G = {}
def add(a, x): G.setdefault(a, []).append(x)
W = 'data-layer="water" class="rm-f-water"'
# river: bank to bank; it runs on under the slabs
w = {n: pts('wall-%d' % n) for n in range(18, 31)}
north = w[20] + w[21] + w[22] + w[23]
west = w[18] + w[24][:8] 
main = (w[18] + w[24] + w[26] + w[30] + w[28] + w[29][::1])
# order: south bank down the west arm, west bank to the end, east bank back up the east arm, inner banks
ring = w[18] + w[24] + w[26] + w[30] + w[28] + w[29] + w[27] + w[25] + w[19]
add('cheval-river', f'<path id="water.cheval-north" {W} d="{d_of(north)}"/>')
P = Polygon(ring); print('river valid', P.is_valid, P.area, 'north', Polygon(north).is_valid)
add('cheval-river', f'<path id="water.cheval" {W} d="{d_of(ring)}"/>')
# roads, traced from the texture
R = [
 [(945,752),(944,730),(946,705),(943,688),(946,672),(950,662),(960,657),(976,656),(1000,656),(1022,657),(1035,650),(1040,638),(1043,628),(1055,623),(1075,622),(1104,625)],
 [(1200,655),(1201,675),(1202,688),(1200,705),(1199,724),(1200,752)],
 [(1232,751),(1265,750),(1295,753),(1315,751),(1325,744),(1329,732),(1326,720),(1328,690),(1328,656)],
 [(912,816),(945,819),(960,816),(975,814),(1000,816),(1006,826),(1010,840),(1018,847),(1040,847),(1062,849),(1070,857),(1073,872),(1073,879)],
 [(882,911),(905,913),(910,922),(914,935),(922,943),(945,946),(960,943),(985,945),(1008,944),(1026,944),(1038,935),(1041,925),(1037,913),(1040,895),(1044,885),(1056,880),(1073,879),(1105,878),(1136,880),(1160,881),(1185,880),(1199,879)],
 [(1200,848),(1200,866),(1199,880),(1199,898),(1198,914),(1201,928),(1202,943),(1199,960),(1194,972),(1184,976),(1165,975),(1145,978),(1137,987),(1135,1005),(1138,1026),(1146,1038),(1160,1042),(1167,1054),(1165,1075),(1168,1098),(1167,1110),(1167,1150),(1168,1168),(1168,1185),(1174,1197),(1190,1201),(1198,1210),(1200,1225),(1199,1250),(1198,1265),(1202,1285),(1208,1294),(1224,1298),(1231,1310),(1232,1335),(1234,1350),(1240,1358),(1258,1363),(1264,1375),(1270,1389),(1285,1393),(1296,1393)],
 [(1010,1199),(1040,1200),(1072,1202),(1090,1201),(1100,1194),(1105,1178),(1116,1169),(1136,1168),(1168,1168)],
 [(1040,1200),(1039,1230),(1041,1255),(1040,1275),(1037,1295),(1041,1318),(1042,1332),(1038,1345),(1036,1355),(1026,1361),(1008,1358),(990,1360),(979,1366),(976,1380),(975,1392)],
]
roads = unary_union([LineString(r).buffer(3.5, quad_segs=2, join_style='round') for r in R]).simplify(.6)
for k, q in enumerate(sorted(roads.geoms, key=lambda q: q.bounds[1]), 1):
    add('ronfaure-land', f'<path id="road.{k}" data-layer="decorations" class="rm-f-road" fill-rule="evenodd" d="{path_of(q)}"/>')
S = json.load(open('style/stencils.json'))
def sten(a, i, n, x, y, k=1, flip=False, layer='decorations'):
    (w0, h0), (ax, ay) = S[n]['size_px'], S[n]['anchor_px']
    f = lambda v: ('%.1f' % v).rstrip('0').rstrip('.')
    t = f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    add(a, f'<use id="{i}" data-layer="{layer}" href="#rm-{n}" x="{f(x-ax*k)}" y="{f(y-ay*k)}" width="{f(w0*k)}" height="{f(h0*k)}"{t}/>')
# mountains in the middle (the anchor is the foot); the two small rocks east of them are too small for a sign
M = [('hill',1089,694,1.1,0),('mountain',1097,787,1.05,1),('hill',1059,744,1.1,0),('hill',1062,808,1.1,1),('hill',1145,784,1.05,0),('hill',1118,814,1,1),('hill',1148,818,1.1,0),('hill',1134,846,1.05,1),('hill',1062,722,1,1),('hill',1118,722,1.1,1)]
for k, (n, x, y, s, f) in enumerate(M, 1): sten('central-hills', f'hills.middle-{k}', n, x, y, s, f, 'landmarks')
# trees where the game map draws them; x, y is the foot
T = [(966,790),(998,778),(1024,812),(1238,720),(1274,740),(1306,729),(1088,853),(1234,868),
 (926,915),(958,905),(1034,884),(986,933),(1082,935),(1060,962),(1178,922),(1144,953),(1240,929),
 (926,1015),(966,994),(1002,1018),(1082,1034),(986,1040),(1184,1034),(1036,1066),(1146,1072),(938,1070),
 (970,1093),(1010,1087),(1074,1101),(1042,1118),(1218,1138),(1200,1184),
 (1010,1275),(984,1300),(948,1324),(1014,1318),(980,1357),(1081,1248),(1112,1280),(1070,1324),(1070,1378)]
adj = json.load(open('scratch/adj.json'))
lines = [LineString(pts(i)) for i in re.findall(r'<path id="(wall-[^"]+)"', dr)]
for k, (x, y) in enumerate(T, 1):
    if str(k) in adj:
        if adj[str(k)] is None: continue
        x, y = adj[str(k)][:2]
    s = (1, .92, 1.07, .95, 1.04)[k % 5]
    if len(adj.get(str(k)) or []) > 2: s = adj[str(k)][2]
    sten('ronfaure-land', f'tree.{k}', 'tree', x, y, s, k % 3 == 0)
    body = LineString([(x, y), (x, y-45*s)]).buffer(17*s, cap_style='flat')
    foot = Point(x, y)
    h = [i for i, l in zip(re.findall(r'<path id="(wall-[^"]+)"', dr), lines) if l.intersects(body)]
    if h: print('tree', k, (x, y), 'on', h)
    if roads.distance(LineString([(x, y), (x, y-20)])) < 4: print('tree', k, (x, y), 'trunk on road')
# west side of the city outline, mirrored from the east side
C = 'data-layer="landmarks" class="rm-s-building"'
add('san-doria-wall', f'<path id="city.west-inner" {C} d="M698,771 L671,744 L671,568"/>')
add('san-doria-wall', f'<path id="city.west-outer" {C} d="M692,776 L661,745 L661,568"/>')
add('san-doria-wall', f'<path id="city.east-inner" {C} d="M902,634 L902,568"/>')
for a, xs in G.items():
    src, n = re.subn(r'(<g id="%s"[^>]*>\n)' % a, lambda m: m.group(1) + '\n'.join(xs) + '\n', src); assert n == 1, a
open('out/decor.svg', 'w').write(src)
