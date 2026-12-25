"""r0: the places where 88/0 differs from its original. Every replacement must match exactly once."""
import pathlib
import re

F = pathlib.Path(__file__).resolve().parent.parent / "out" / "drawing.svg"
s = F.read_text(encoding="utf-8")


def line(i):
    m = re.findall(r'<path id="%s" [^>]*/>' % re.escape(i), s)
    assert len(m) == 1, (i, len(m))
    return m[0]


def put(i, new):
    global s
    s = s.replace(line(i), new)


def sub(i, old, new):
    el = line(i)
    assert el.count(old) == 1, (i, old, el.count(old))
    put(i, el.replace(old, new))


def drop(i):
    global s
    el = line(i) + "\n"
    assert s.count(el) == 1
    s = s.replace(el, "")


def d(i):
    return re.search(r' d="([^"]*)"', line(i)).group(1)


def wall(i, path, cls="rm-s-wall", extra=""):
    return f'<path id="{i}" data-layer="walls" class="{cls}"{extra} d="{path}"/>'


def after(i, *els):
    put(i, "\n".join((line(i),) + els))


BUILT = "rm-s-wall_built"
FAR = ' data-unreached="1"'

# K-8, J-9, L-8: the south edge of the eastern field, with the gate to Bastok Markets [S]
OLD_S = d("wall-3")
i0 = OLD_S.index("L1281,1191 L1287,1185")
NOTCH = ("L1303,1190 L1308,1191 L1313,1190 L1318,1186 L1319,1181 L1318,1140 L1319,1125 L1318,1108 "
         "L1319,1092 L1318,1076 L1321,1053 L1329,1038 L1337,1033 L1344,1032 L1357,1037 L1363,1043 "
         "L1373,1061 L1378,1063 L1382,1058 L1388,1044 L1396,1036 L1404,1032 L1428,1030 L1445,1033 "
         "L1453,1037 L1460,1045 L1467,1059 L1471,1063 L1484,1062 L1502,1064 L1528,1064")
BEND_OLD = "L972,1266 L981,1257 L999,1253 L1026,1255 L1031,1249 L1033,1239 L1037,1232 L1047,1224 L1057,1223"
BEND_NEW = "L971,1270 L976,1264 L985,1257 L995,1255 L1000,1246 L1004,1235 L1010,1229 L1016,1226 L1034,1222 L1057,1223"
west = OLD_S[:i0] + "L1281,1191 L1289,1191 L1292,1197"
assert west.count(BEND_OLD) == 1
west = west.replace(BEND_OLD, BEND_NEW)
# H-11: the closed gate; behind it nobody walks
head = "M996,1373 L997,1372 L999,1342 L993,1337 L976,1339 L951,1335 "
assert west.startswith(head)
put("wall-3", "\n".join((
    wall("wall-3", "M970,1338 L951,1335 " + west[len(head):]),
    wall("wall-70", "M996,1373 L997,1372 L999,1342 L993,1337 L976,1339 L970,1338", extra=FAR),
    wall("wall-71", "M1300,1197 " + NOTCH, extra=' data-trace="land"'),
    wall("wall-72", "M970,1338 L969,1353", BUILT),
)))
f = d("floor-20")
a, b = f.index("L1281,1191 L1287,1185"), f.index("L1538,1063")
sub("floor-20", f[a:b], "L1281,1191 L1289,1191 L1292,1197 L1300,1197 " + NOTCH + " ")
sub("floor-20", BEND_OLD, BEND_NEW)
drop("wall-68")
drop("wall-te11b3")
drop("floor-27")

# F-9: the ramp up the cliff between the west lowland and the east highland
EDGE_OLD = "L813,1095 L789,1108 L782,1119 L784,1128 L779,1142 L782,1150 L780,1160"
EDGE_NEW = "L813,1095 L798,1101 L788,1105 L784,1113 L783,1122 L785,1129 L782,1135 L782,1150 L780,1160"
sub("floor-20", EDGE_OLD, EDGE_NEW)
sub("floor-2", "L780,1160 L782,1150 L779,1142 L784,1128 L782,1119 L789,1108 L813,1095",
    "L780,1160 L783,1150 L783,1135 L785,1129 L783,1122 L784,1113 L788,1105 L798,1101 L813,1095")
w2 = d("wall-2")
n, rest = w2.split(" L789,1108 L782,1119 L784,1128 L779,1142 L782,1150 ")
south_end = " L969,1353 L977,1360 L983,1374 L984,1374"
assert rest.endswith(south_end)
put("wall-2", "\n".join((
    wall("wall-2", n + " L798,1101 L788,1105 L784,1113 L783,1122 L785,1129 L782,1135"),
    wall("wall-73", "M782,1150 " + rest[:-len(south_end)] + " L969,1353"),
    wall("wall-74", "M969,1353 L977,1360 L983,1374 L984,1374", extra=FAR),
    wall("ledge-tc1a13", "M788,1105 L783,1100 L771,1100 L767,1106 L767,1123", extra=' data-trace="land"'),
    wall("ledge-75", "M760,1109 L760,1133 L763,1137 L775,1138"),
    wall("ledge-76", "M775,1112 L775,1138 L775,1147 L782,1150"),
)))

# F-7: the gate and the cave to Grauberg [S]
CAVE_OLD = "L791,887 L780,879 L775,870 L775,862 L768,857 L761,863 L755,880 L745,888"
sub("floor-7", CAVE_OLD,
    "L791,887 L784,883 L772,883 L772,873 L777,873 L776,861 L785,854 L782,849 L770,857 L764,860 "
    "L761,864 L758,873 L764,873 L764,883 L753,883 L745,888")
w23 = d("wall-23")
east, west23 = w23.split(" L780,879 L775,870 L775,862 L768,857 L761,863 L755,880 ")
# E-7: the closed palisade
assert west23.endswith("L593,852 L583,840")
west23 = west23[:-len("L583,840")] + "L587,845"
put("wall-23", "\n".join((
    wall("wall-23", "M782,849 L770,857 L764,860 L761,864 L758,873 L753,883 " + west23),
    wall("wall-77", east + " L784,883 L777,873 L776,861 L785,854"),
    wall("wall-78", "M758,873 L764,873 L764,883 L753,883", BUILT),
    wall("wall-79", "M777,873 L772,873 L772,883 L784,883", BUILT),
    wall("wall-80", "M587,845 L583,840", extra=FAR),
    wall("wall-81", "M571,845 L587,845", BUILT),
)))
w22 = d("wall-22")
assert w22.startswith("M572,840 L571,841 L569,865")
put("wall-22", wall("wall-22", w22.replace("M572,840 L571,841 ", "M571,845 ")) + "\n"
    + wall("wall-82", "M572,840 L571,841 L571,845", extra=FAR))

# E-11: the closed gate, and the way behind it
g = " L563,1456 L553,1464"
p, q = d("wall-16").split(g)
put("wall-16", "\n".join((
    wall("wall-16", p + " L563,1456"),
    wall("wall-83", "M563,1456 L553,1464" + q, extra=FAR),
    wall("wall-84", "M563,1456 L585,1463", BUILT),
)))
p, q = d("wall-17").split(" L585,1463 ")
put("wall-17", wall("wall-17", "M585,1463 " + q) + "\n" + wall("wall-85", p + " L585,1463", extra=FAR))

# D-9: the guard house is gone, a round fort stands near by, its floor runs on under it
sub("floor-2", " M525,1275 L520,1281 L513,1276 L512,1272 L517,1268 Z", "")
put("wall-t1ca96", wall("wall-t0f227", "M536,1252 L542,1252 L547,1257 L547,1263 L542,1268 L536,1268 L531,1263 L531,1257 Z",
                        BUILT, ' data-trace="land"'))


def ctx(i, path, far=False, area="field"):
    return f'<path id="{i}" data-layer="context" class="rm-f-floor_{area}"{FAR if far else ""} d="{path}"/>'


# the ways past the exits: two new ones; the caves end with the data; the C-8 way is gone but for its tunnel
put("floor-24", ctx("floor-24", "M1381,376 L1389,369 L1403,367 L1404,372 L1392,374 L1384,382 Z"))
put("floor-25", ctx("floor-25", "M1349,727 L1357,721 L1371,719 L1372,725 L1361,726 L1352,733 Z"))
put("floor-26", ctx("floor-26", "M1444,760 L1452,753 L1467,751 L1468,757 L1457,758 L1447,764 Z"))
put("floor-30", ctx("floor-30", "M430,1066 L436,1066 L436,1074 L430,1074 Z", True))
after("floor-30",
      ctx("floor-31", "M782,849 L788,847 L797,847 L814,850 L813,857 L797,853 L791,853 L785,854 Z"),
      ctx("floor-32", "M1292,1197 L1300,1197 L1300,1202 L1302,1208 L1306,1214 L1315,1224 L1309,1230 L1300,1219 L1295,1212 L1292,1203 Z"))

# the foot of the gorge: no path reaches it here
for i in re.findall(r'<path id="(wall-[^"]+)"', s[s.index('<g id="gorge"'):s.index('<g id="west-lowland"')]):
    if i not in ("wall-t1677f", "wall-t9e882"):  # the timber bridge on the land above
        el = line(i)
        put(i, el.replace(" d=", FAR + " d="))

ids = re.findall(r' id="([^"]+)"', s)
assert len(ids) == len(set(ids)), "an id twice"
F.write_text(s, encoding="utf-8")
print("written")
