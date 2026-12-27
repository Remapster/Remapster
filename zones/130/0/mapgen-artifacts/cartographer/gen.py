"""Writes out/drawing.svg. Each repeated part is drawn once and mirrored / turned by 72 degrees."""
import math, re, os
from shapely.geometry import Polygon, MultiPolygon, LineString, Point
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CX, CY = 1024.0, 991.6
AX = math.radians(18)
groups, order = {}, []
count = [0]


def group(i, name):
    groups[i] = (name, [])
    order.append(i)


def emit(area, layer, cls, d, extra=''):
    count[0] += 1
    kind = {'walls': 'wall', 'walls-hidden': 'wall'}.get(layer, 'floor')
    if layer.startswith('floor'):
        extra += ' fill-rule="evenodd"'
    groups[area][1].append(f'<path id="{kind}-{count[0]}" data-layer="{layer}" class="{cls}"{extra} d="{d}"/>')


def rnd(pts):
    out = []
    for x, y in pts:
        p = (round(x), round(y))
        if not out or out[-1] != p:
            out.append(p)
    return out


def dline(pts, closed=False):
    p = rnd(pts)
    if closed and p[0] == p[-1]:
        p = p[:-1]
    return 'M' + ' L'.join(f'{x} {y}' for x, y in p) + (' Z' if closed else '')


def wall(area, pts, cls='wall_built', closed=False, extra='', layer='walls'):
    emit(area, layer, 'rm-s-' + cls, dline(pts, closed), extra)


def hidden(area, pts, cls='wall_built'):
    wall(area, pts, cls, layer='walls-hidden')


def pit(area, pts):
    wall(area, pts, closed=True, extra=' data-pit="1"')


def floor(area, level, pts, holes=(), cls='floor_built', layer=None, extra=''):
    g = Polygon(rnd(pts)).buffer(0)
    for h in holes:
        g = g.difference(Polygon(rnd(h)).buffer(0))
    polys = list(g.geoms) if isinstance(g, MultiPolygon) else [g]
    d = []
    for p in polys:
        if p.area < 4:
            continue
        p = orient(p)
        d.append(dline(p.exterior.coords, True))
        d += [dline(r.coords, True) for r in p.interiors]
    emit(area, layer or f'floor-L{level}', 'rm-f-' + cls, ' '.join(d), extra)


def turn(k):
    a = math.radians(72 * k)
    c, s = math.cos(a), math.sin(a)
    return lambda q: [(CX + (x - CX) * c - (y - CY) * s, CY + (x - CX) * s + (y - CY) * c) for x, y in q]


def mirror(q):
    """about the axis of the right-hand group, 18 degrees below east"""
    c, s = math.cos(2 * AX), math.sin(2 * AX)
    return [(CX + (x - CX) * c + (y - CY) * s, CY + (x - CX) * s - (y - CY) * c) for x, y in q]


def polar(r, t=0.0, a=AX):
    return (CX + r * math.cos(a) - t * math.sin(a), CY + r * math.sin(a) + t * math.cos(a))


def flip(q):
    """about x = 1024"""
    return [(2048 - x, y) for x, y in q]


UN = ' data-unreached="1"'

# ---------------------------------------------------------------- end island (canonical: right group, north end)
A_top = [(1328, 1031), (1314, 1028), (1309, 1025), (1308, 1018), (1309, 1008), (1315, 1002), (1316, 985),
         (1315, 962), (1313, 947), (1315, 940), (1320, 935), (1327, 934), (1334, 935), (1338, 939), (1341, 943),
         (1358, 941), (1361, 940), (1361, 936), (1364, 930), (1370, 927), (1377, 927), (1382, 931), (1385, 937),
         (1390, 939), (1394, 945), (1396, 953)]
A_right = [(1397, 961), (1398, 978), (1405, 986), (1406, 995), (1405, 1009), (1402, 1013), (1388, 1012)]
A_south = [(1373, 1037), (1354, 1033), (1351, 1031)]
A_court = [(1342, 1032), (1338, 1031)]
PITS = [
    [(1357, 953), (1352, 955), (1351, 965), (1345, 973), (1345, 980), (1353, 980), (1353, 976), (1360, 966), (1360, 955)],
    [(1345, 988), (1353, 988), (1353, 1000), (1345, 1000)],
    [(1345, 1007), (1353, 1007), (1352, 1018), (1344, 1017)],
    [(1343, 1026), (1351, 1027), (1351, 1031), (1342, 1032)],
    [(1360, 955), (1366, 954), (1367, 965), (1360, 966)],
    [(1384, 954), (1396, 953), (1397, 961), (1385, 962)],
]
A_BR = [
    [(1330, 980), (1353, 980), (1353, 988), (1330, 988)],
    [(1329, 1016), (1352, 1018), (1351, 1027), (1328, 1025)],
]


def end_island(area, T, base):
    f = lambda q: T(q)
    rim = A_top + A_right + A_south + A_court
    floor(area, base, f(rim), [f(p) for p in PITS])
    for b in A_BR:
        floor(area, base + 1, f(b))
    wall(area, f(A_top))
    wall(area, f(A_right))
    wall(area, f(A_south))
    wall(area, f(A_court))
    for p in PITS:
        pit(area, f(p))
    # bridges: their edges over the court
    wall(area, f([(1345, 980), (1330, 980), (1326, 980), (1326, 966), (1337, 966)]))
    wall(area, f([(1345, 988), (1330, 988), (1329, 1016), (1344, 1017)]))
    wall(area, f([(1343, 1026), (1328, 1025), (1328, 1031)]))
    hidden(area, f([(1345, 980), (1345, 988)]))
    hidden(area, f([(1344, 1017), (1343, 1026)]))
    # the ledge north of the stairs' landing, terrace edge, sides of the high round spot
    wall(area, f([(1315, 957), (1336, 955)]))
    wall(area, f([(1358, 941), (1357, 953)]))
    wall(area, f([(1361, 940), (1366, 940), (1366, 949)]))
    wall(area, f([(1385, 937), (1381, 938), (1382, 949)]))
    # the way under the terrace to the exit
    hidden(area, f([(1353, 1000), (1364, 1000)]))
    hidden(area, f([(1353, 1007), (1364, 1007)]))


# ---------------------------------------------------------------- middle island and walkways
B_body = [polar(296, -4), (1311, 1068), (1316, 1065), (1321, 1066)]
B_under = [(1321, 1066), (1328, 1068)]
B_body2 = [(1328, 1068), (1364, 1077), (1369, 1083)]
B_neck = [(1369, 1083), (1368, 1088), (1376, 1090), (1377, 1085)]
B_lobe = [(1377, 1085), (1382, 1085), (1392, 1088), (1394, 1093), (1391, 1101), (1395, 1105), polar(391)]
W_in_w = [(1328, 1031), (1326, 1043), (1321, 1066), polar(305)]
W_in_e = [(1338, 1031), (1337, 1040), (1335, 1050), (1331, 1057), (1328, 1068), (1325, 1077), (1328, 1083), (1345, 1088)]
W_out_o = [(1388, 1012), (1387, 1030), (1384, 1050), (1381, 1068), (1377, 1085), polar(364)]
W_out_i = [(1373, 1037), (1370, 1057), (1373, 1064), (1369, 1083), polar(353)]


def both(q):
    """a line from the north to the axis, gone on to the south"""
    return q + mirror(q)[::-1][1:]


def middle(area, T, base, broken):
    m = lambda q: T(mirror(q))
    half = B_body + B_body2 + B_neck + B_lobe
    ring = half + mirror(half)[::-1]
    floor(area, base, T(ring))
    for f in (T, m):
        wall(area, f(B_body))
        wall(area, f(B_body2 + (B_neck[1:] if broken else [])))
        hidden(area, f(B_under))
        if not broken:
            hidden(area, f(B_neck[:-1]))
        wall(area, f(W_in_e))
    lob = both(B_lobe)
    wall(area, T(lob))
    wall(area, T(both(W_in_w)))
    inner = both(W_in_w)
    e = W_in_e
    floor(area, base + 1, T(inner + mirror(e) + e[::-1]))
    if not broken:
        floor(area, base + 1, T(both(W_out_o) + both(W_out_i)[::-1]))
        wall(area, T(both(W_out_o)))
        wall(area, T(both(W_out_i)))
    # footbridge to the head of the great pipe, and the way in
    fb = [polar(296, -4), polar(277, -4), polar(277, 4), polar(296, 4)]
    floor(area, base, T(fb))
    wall(area, T(fb[:2]))
    wall(area, T(fb[2:]))
    floor(area, base, T([polar(277, -4), polar(241, -4), polar(241, 4), polar(277, 4)]),
          layer='context', extra=' data-covered="yes"')
    pipe_l = [polar(193, -7), polar(254, -7), polar(261, -11), polar(277, -11), polar(277, -4)]
    pipe_r = [polar(193, 7), polar(254, 7), polar(261, 11), polar(277, 11), polar(277, 4)]
    floor(area, base + 1, T(pipe_l + pipe_r[::-1]))
    wall(area, T(pipe_l), extra=UN)
    wall(area, T(pipe_r), extra=UN)


SIDES = [('east', 'East islands', 0, 0), ('north-east', 'North-east islands', -1, 1),
         ('north-west', 'North-west islands', -2, 0), ('west', 'West islands', -3, 0)]
for i, name, k, base in SIDES:
    group(i, name)
    T = turn(k)
    end_island(i, T, base)
    end_island(i, lambda q, T=T: T(mirror(q)), base)
    middle(i, T, base, k == -2)
    if k == -2:
        for corner, inner, pts in (
                (T([(1388, 1012)]), T([(1373, 1037)]),
                 [(787, 716), (787, 720), (791, 722), (785, 727), (782, 735), (777, 742)]),
                (T(mirror([(1388, 1012)])), T(mirror([(1373, 1037)])),
                 [(838, 679), (839, 684), (836, 689), (846, 683), (854, 683)])):
            p = corner + pts + inner
            floor(i, base, p)
            wall(i, p[:2])
            wall(i, p[1:-2], cls='wall')
            wall(i, p[-3:])

# ledges beside the wide steps of the north-west middle island (elsewhere the outer walkway covers them)
wall('north-west', [(823, 687), (815, 690), (821, 698)])
wall('north-west', [(796, 704), (803, 700), (808, 707)])

# ---------------------------------------------------------------- outer islands
O = [(1461, 1000), (1461, 997), (1463, 995), (1474, 995), (1475, 998), (1475, 1004), (1478, 1006), (1482, 1007),
     (1482, 1018), (1480, 1020), (1474, 1020), (1474, 1034), (1498, 1037), (1502, 1041), (1500, 1055), (1497, 1080),
     (1490, 1107), (1487, 1110), (1482, 1109), (1478, 1123), (1484, 1126), (1483, 1133), (1487, 1138), (1486, 1143),
     (1483, 1146), (1479, 1146), (1477, 1150), (1465, 1146), (1467, 1137), (1461, 1132), (1465, 1121), (1471, 1122),
     (1475, 1107), (1462, 1105), (1459, 1101), (1464, 1076), (1456, 1074), (1454, 1071), (1458, 1036), (1461, 1034),
     (1467, 1034), (1467, 1020), (1462, 1019), (1461, 1011), (1456, 1008), (1455, 1003), (1458, 1000)]
O_step = [(1478, 1082), (1485, 1090), (1484, 1102), (1491, 1104)]
for sub, i, name, k in ((536, 'room-536', 'Room 536', 0), (537, 'room-537', 'Room 537', -1),
                        (538, 'room-538', 'Room 538', -2), (539, 'room-539', 'Room 539', -3)):
    group(i, name)
    T = turn(k)
    floor(i, 0, T(O), cls='floor_field')
    wall(i, T(O), cls='wall', closed=True)
    wall(i, T(O_step), cls='wall')

# ---------------------------------------------------------------- landings of the teleport towers
L = [(1029, 548), (1033, 548), (1033, 570), (1029, 580), (1029, 595), (1036, 597), (1036, 609), (1031, 615),
     (1030, 621), (1024, 624)]
for i, name, k in (('room-533', 'Room 533', 0), ('room-532', 'Room 532', 1), ('room-531', 'Room 531', 2),
                   ('room-535', 'Room 535', 3), ('room-534', 'Room 534', 4)):
    group(i, name)
    T = turn(k)
    full = L + flip(L)[::-1][1:]
    floor(i, 0, T(full))
    wall(i, T(full))
    floor(i, 0, T([(1019, 548), (1019, 514), (1029, 514), (1029, 548)]), layer='context', extra=' data-covered="yes"')

# ---------------------------------------------------------------- landing of the Hall of the Gods
group('room-524', 'Room 524')
H = [(1028, 1500), (1028, 1490), (1034, 1490), (1036, 1488), (1036, 1484), (1047, 1483), (1047, 1462), (1032, 1461),
     (1030, 1456), (1024, 1453)]
full = H + flip(H)[::-1][1:]
floor('room-524', 0, full)
wall('room-524', full)
floor('room-524', 0, [(1020, 1500), (1028, 1500), (1028, 1534), (1020, 1534)], layer='context', extra=' data-covered="yes"')

# ---------------------------------------------------------------- the ring and its spokes
group('ring', 'Ring round the shrine')


def arc(r, a0, a1, step=6):
    n = max(1, round(abs(a1 - a0) / step))
    return [polar(r, 0, math.radians(a0 + (a1 - a0) * j / n)) for j in range(n + 1)]


def bulge(a):
    c = polar(190, 0, math.radians(a))
    lo = math.degrees(math.asin(12 / 193))
    return [(c[0] + 12.5 * math.cos(math.radians(a + d)), c[1] + 12.5 * math.sin(math.radians(a + d)))
            for d in (75, 45, 15, -15, -45, -75)], lo


outer = []
a = 37.0
for b in (-16.0, -90.0, -164.0):
    pts, lo = bulge(b)
    outer += arc(193, a, b + lo) + pts
    a = b - lo
outer += arc(193, a, -217)
R_IN = 127.5
floor('ring', 0, outer + arc(R_IN, -217, 37), cls='floor_field')
SP = [14.5, -46.0, -134.0, -194.5]
hw = math.degrees(math.asin(8 / R_IN))
wall('ring', arc(R_IN, 37, SP[0] + hw)[::-1] + outer + arc(R_IN, -217, SP[3] - hw), extra=UN)
for s0, s1 in zip(SP, SP[1:]):
    wall('ring', arc(R_IN, s0 - hw, s1 + hw), extra=UN)
for s in SP:
    hidden('ring', [polar(R_IN, 8, math.radians(s)), polar(R_IN, -8, math.radians(s))])
    side = [(94, 5), (112, 5), (R_IN, 8), (158, 8), (168, 6), (172, 2)]
    A = math.radians(s)
    p = [polar(r, t, A) for r, t in side] + [polar(r, -t, A) for r, t in side[::-1]]
    floor('ring', 1, p)
    wall('ring', p, extra=UN)

# ---------------------------------------------------------------- the shrine's forecourt (right half; mirrored)
group('room-526', "Room 526")
group('shrine-bridge', 'Great bridge')
group('south', 'South island')
F_mid = [(1033, 1081), (1042, 1081), (1042, 1097), (1038, 1110), (1039, 1118), (1045, 1118), (1048, 1121)]
F_mid2 = [(1053, 1175), (1055, 1182), (1053, 1187)]
N1 = [(1048, 1121), (1058, 1119), (1061, 1134), (1059, 1153), (1046, 1155), (1050, 1136)]
N2 = [(1048, 1164), (1060, 1161), (1062, 1173), (1053, 1175), (1051, 1169)]
E1 = [(1058, 1119), (1061, 1115), (1083, 1107), (1099, 1096), (1105, 1100), (1113, 1100), (1120, 1098), (1130, 1108),
      (1138, 1108), (1144, 1111), (1146, 1118), (1145, 1125), (1152, 1134), (1141, 1146), (1141, 1153), (1138, 1161),
      (1131, 1165), (1125, 1164), (1119, 1161), (1096, 1172)]
E2 = [(1078, 1178), (1067, 1180), (1063, 1179), (1062, 1173)]
for sd in (lambda q: q, flip):
    area = 'room-526'
    floor(area, 1, sd(F_mid + [(1050, 1136), (1046, 1155), (1059, 1153), (1060, 1161), (1048, 1164), (1051, 1169)]
                      + F_mid2[:2] + [(1024, 1182), (1024, 1081)]))
    floor(area, 1, sd(E1 + E2 + [(1060, 1161), (1059, 1153), (1061, 1134)]))
    floor(area, 2, sd([(1129, 1139), (1134, 1145), (1120, 1154), (1115, 1148)]))
    wall(area, sd(F_mid))
    wall(area, sd(F_mid2))
    wall(area, sd(E1))
    wall(area, sd(E2))
    pit(area, sd(N1))
    pit(area, sd(N2))
    # sunken court with its two stairs and the bridge over its way out
    wall(area, sd([(1098, 1119), (1106, 1133), (1101, 1138), (1092, 1142)]))
    wall(area, sd([(1110, 1111), (1120, 1124), (1125, 1125), (1131, 1133), (1129, 1139), (1115, 1148), (1110, 1146),
                   (1098, 1152)]))
    wall(area, sd([(1141, 1146), (1134, 1145), (1120, 1154), (1119, 1161)]))
    hidden(area, sd([(1101, 1117), (1091, 1102)]))
    hidden(area, sd([(1108, 1113), (1098, 1097)]))
floor('room-526', 1, [(1015, 1081), (1015, 1038), (1033, 1038), (1033, 1081)], layer='context', extra=' data-covered="yes"')

# ---------------------------------------------------------------- the bridge, its side walls and the two pipes
for sd in (lambda q: q, flip):
    b = 'shrine-bridge'
    inner = [(1030, 1182), (1043, 1182), (1043, 1190), (1037, 1197), (1037, 1267), (1043, 1274), (1043, 1281), (1030, 1281)]
    floor(b, 0, sd([(1024, 1182)] + inner[1:-1] + [(1024, 1281)]))
    wall(b, sd(inner))
    wall(b, sd([(1053, 1187), (1053, 1274)]))
    wall(b, sd([(1043, 1182), (1055, 1182)]))
    wall(b, sd([(1043, 1281), (1057, 1281)]))
    pipe = [(1078, 1178), (1078, 1171), (1083, 1166), (1090, 1166), (1096, 1172), (1128, 1270), (1127, 1278),
            (1121, 1283), (1115, 1283), (1110, 1277)]
    floor(b, 1, sd(pipe))
    wall(b, sd(pipe), closed=True, extra=UN)

# ---------------------------------------------------------------- the south island (right half; mirrored)
S1 = [(1053, 1274), (1057, 1275), (1058, 1285), (1066, 1285), (1069, 1288), (1070, 1295), (1102, 1289), (1104, 1285),
      (1103, 1280), (1106, 1277), (1110, 1277)]
S2 = [(1128, 1270), (1145, 1264), (1149, 1266), (1155, 1265), (1160, 1269), (1162, 1275), (1160, 1281), (1157, 1284),
      (1167, 1306), (1174, 1305), (1180, 1309), (1183, 1317), (1181, 1324), (1177, 1327), (1179, 1335), (1176, 1338),
      (1155, 1345), (1154, 1351), (1149, 1357), (1142, 1359), (1136, 1357), (1132, 1353), (1123, 1356), (1076, 1366)]
FIN = [(1076, 1366), (1075, 1358), (1072, 1352), (1067, 1350), (1062, 1351), (1059, 1357), (1059, 1368), (1061, 1379),
       (1067, 1386), (1072, 1385), (1076, 1378)]
S3 = [(1059, 1368), (1042, 1369), (1041, 1376), (1036, 1383), (1030, 1386), (1024, 1387)]
P = [
    [(1149, 1304), (1157, 1302), (1158, 1307), (1152, 1311), (1145, 1315), (1151, 1330), (1143, 1333), (1138, 1318),
     (1139, 1313), (1147, 1310)],
    [(1146, 1341), (1153, 1338), (1155, 1342), (1150, 1345), (1147, 1344)],
    [(1113, 1306), (1117, 1305), (1121, 1317), (1126, 1318), (1130, 1322), (1134, 1336), (1127, 1339), (1122, 1322),
     (1117, 1320), (1115, 1316)],
    [(1129, 1347), (1137, 1344), (1137, 1348), (1131, 1351)],
]
for sd in (lambda q: q, flip):
    s = 'south'
    pipe_end = [(1115, 1283), (1121, 1283), (1127, 1278)]
    rim = [(1024, 1281), (1057, 1281)] + S1[2:] + pipe_end + S2 + FIN[1:7] + S3
    floor(s, 0, sd(rim), [sd(p) for p in P])
    floor(s, 1, sd([(1120, 1341), (1158, 1328), (1161, 1335), (1122, 1349)]))
    wall(s, sd(S1))
    wall(s, sd(S2))
    wall(s, sd(S3))
    wall(s, sd(FIN), closed=True)
    for p in P:
        pit(s, sd(p))
    # terrace edges and stairs' sides
    wall(s, sd([(1058, 1285), (1059, 1299), (1052, 1301), (1049, 1306), (1051, 1326)]))
    wall(s, sd([(1070, 1295), (1073, 1319)]))
    wall(s, sd([(1061, 1310), (1064, 1333), (1069, 1334), (1091, 1330)]))
    wall(s, sd([(1099, 1328), (1110, 1326), (1114, 1328), (1120, 1341), (1158, 1328), (1152, 1311)]))
    wall(s, sd([(1123, 1356), (1122, 1349), (1161, 1335), (1164, 1342)]))
    wall(s, sd([(1135, 1268), (1146, 1296)]))
    wall(s, sd([(1150, 1288), (1157, 1302)]))
    wall(s, sd([(1036, 1344), (1037, 1357), (1041, 1361), (1042, 1369)]))
    hidden(s, sd([(1091, 1330), (1093, 1342)]))
    hidden(s, sd([(1099, 1328), (1101, 1340)]))
    for p, q in (((1127, 1339), (1129, 1347)), ((1134, 1336), (1137, 1344)), ((1143, 1333), (1146, 1341)),
                 ((1151, 1330), (1153, 1338))):
        hidden(s, sd([p, q]))

# ---------------------------------------------------------------- write
src = open(os.path.join(ROOT, 'out', 'drawing.svg')).read()
head = src[:src.index('</defs>') + 7]
body = ''.join(f'\n<g id="{i}" data-name="{groups[i][0]}">\n' + '\n'.join(groups[i][1]) + '\n</g>' for i in order)
open(os.path.join(ROOT, 'out', 'drawing.svg'), 'w').write(head + body + '\n</svg>\n')
print(count[0], 'shapes')
