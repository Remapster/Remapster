"""Writes out/drawing.svg from one set of points: walls and the floor edges share them. Run: ./mgpy scratch/gen.py"""
import re, pathlib
from shapely.geometry import Polygon
from shapely.ops import unary_union

ROOT = pathlib.Path(__file__).resolve().parent.parent
B, N = "rm-s-wall_built", "rm-s-wall"
FB, FF = "rm-f-floor_built", "rm-f-floor_field"
SHIFT = (-512, 384)  # the broken end of the square hall is that of the great hall again


def P(s):
    return [tuple(map(int, p.split(","))) for p in s.split()]


def sh(pts):
    return [(x + SHIFT[0], y + SHIFT[1]) for x, y in pts]


# --- natural walls, tunnel by tunnel ---------------------------------------------------
w2g_s = P("883,794 881,808 876,842 875,868 879,885 890,888 900,900 910,911 922,917 958,914 982,914 1006,921 1026,929 "
          "1030,922 1038,916 1046,919 1051,927 1079,916 1097,913 1124,903 1139,903")
w2g_n = P("907,794 914,826 912,842 912,876 920,888 930,882 952,878 976,878 994,880 1023,891 1039,892 1054,889 1083,877 "
          "1088,884 1094,885 1101,877 1139,873")
cave_e = P("1280,912 1290,938 1296,953 1302,981 1301,1002 1290,1017 1273,1025 1268,1042 1250,1044 1242,1036 1232,1035 "
           "1224,1043 1190,1040 1174,1042 1167,1053 1167,1074 1171,1098 1169,1112 1160,1125 1156,1140 1158,1158 1141,1163 "
           "1131,1177 1132,1188 1144,1195 1160,1198 1164,1216 1163,1233 1155,1264 1141,1281 1087,1292 1081,1279 1070,1274 "
           "1060,1280 1054,1296 1033,1296 1029,1304 1041,1331 1034,1341 1035,1349 1042,1354 1040,1377 1048,1391 1061,1393 "
           "1093,1390 1118,1395 1126,1395")
cave_nw = P("1254,910 1259,944 1268,948 1271,958 1264,968 1265,992 1260,1003 1239,1008 1189,1003 1160,1007 1152,1014 "
            "1153,1024 1145,1033 1133,1037 1129,1059 1133,1083 1133,1108 1123,1139 1111,1149 1088,1141 1041,1141 1035,1149 "
            "1024,1156 1010,1151 1003,1138 978,1140 925,1150 902,1150 864,1136 846,1132 838,1142 824,1143 812,1138 793,1152 781,1154")
cave_sw = P("781,1174 804,1174 828,1170 856,1170 868,1164 881,1167 888,1178 894,1193 885,1209 885,1230 888,1256 900,1271 "
            "913,1280 919,1294 970,1292 980,1281 993,1284 1000,1296 1001,1314 1005,1336 1003,1374 1006,1396 1017,1414 "
            "1035,1427 1063,1430 1097,1425 1126,1419")
trem_n = P("627,1257 600,1260 584,1268 573,1261 548,1265 530,1262 528,1243 533,1187 530,1164 516,1159 507,1142 490,1132 "
           "480,1130 472,1138 458,1134 426,1137 411,1136 401,1126 402,1081 388,1047 388,1034 390,1020 397,1003")
trem_s = P("627,1287 613,1287 583,1298 552,1302 510,1291 497,1275 491,1253 496,1189 493,1173 478,1161 462,1169 425,1174 "
           "396,1171 372,1150 364,1128 372,1114 366,1100 364,1079 354,1053 352,1030 359,1003")
trem_ctx = P("359,1003 365,984 365,955 402,955 402,982 397,1003")
pass_w = P("742,1294 750,1344")
pass_e = P("768,1296 778,1322 774,1332 779,1344")
pass_ctx = P("750,1344 757,1382 790,1382 779,1344")
shaft = P("1139,1690 1134,1718 1132,1738 1122,1766 1118,1790 1125,1811 1140,1820 1155,1815 1163,1800 1155,1783 1160,1764 "
          "1170,1734 1170,1720 1163,1700 1162,1690")
ch_ne = P("1178,1395 1205,1389 1231,1387 1254,1366 1262,1376 1277,1384 1287,1377 1292,1364 1315,1373 1322,1384 1325,1410 "
          "1316,1437 1280,1448 1249,1439 1231,1427 1218,1415 1206,1415 1198,1421 1178,1419")
ch_me = P("1178,1526 1207,1519 1231,1515 1254,1496 1280,1490 1318,1503 1325,1533 1321,1558 1313,1567 1280,1576 1248,1567 "
          "1231,1555 1205,1554 1178,1550")
ch_se = P("1178,1653 1217,1647 1236,1640 1254,1623 1280,1618 1301,1624 1303,1632 1299,1641 1304,1650 1314,1652 1325,1656 1326,1666 1319,1689 1312,1696 1277,1704 "
          "1253,1698 1231,1683 1205,1682 1178,1677")
ch_mw = P("1126,1525 1095,1518 1074,1516 1050,1495 1021,1490 991,1499 983,1508 979,1540 990,1567 1023,1576 1057,1567 "
          "1073,1555 1099,1554 1126,1549")
ch_sw = P("1126,1651 1097,1646 1072,1644 1055,1632 1021,1624 988,1635 978,1666 984,1694 996,1703 1021,1710 1056,1701 "
          "1075,1684 1096,1681 1126,1675")
# --- the rounded, fallen-in ends of the corridors ----------------------------------------
cap_w = P("550,755 541,757 535,766 535,773 541,780 550,781")
cap_e = P("986,755 996,757 1001,766 1000,775 994,781 986,781")
cap_s = P("754,860 759,870 768,873 776,869 781,860")
cap_n = P("1139,1316 1140,1310 1147,1303 1158,1303 1164,1310 1165,1316")
# --- built walls -------------------------------------------------------------------------
wh_n = P("500,627 653,627 653,742 922,742 922,755 986,755")
wh_w = P("500,653 627,653 627,742 614,742 614,755 550,755")
wh_sw = P("550,781 614,781 614,794 754,794 754,860")
wh_s = P("781,860 781,794 883,794")
wh_se = P("907,794 922,794 922,781 986,781")
gh_w = P("1139,873 1139,627 1267,627 1267,538 1254,538 1254,358 1434,358 1434,371 1549,371 1549,572")
gh_e = P("1523,572 1523,397 1434,397 1434,410 1306,410 1306,538 1293,538 1293,847")
gh_s = P("1139,903 1139,910 1254,910")
gh_se = P("1293,847 1297,858 1297,868 1296,884 1289,900 1280,912")
sq_n = P("627,1257 627,1139 781,1139 781,1154")
sq_e = P("781,1174 781,1231")
sq_s, sq_se = sh(gh_s), sh(gh_se)
sq_s[0] = (627, 1287)
sh_nw = P("1126,1395 1126,1382 1139,1382 1139,1316")
sh_ne = P("1165,1316 1165,1382 1178,1382 1178,1395")
sh_w1, sh_w2 = P("1126,1419 1126,1525"), P("1126,1549 1126,1651")
sh_e1, sh_e2 = P("1178,1419 1178,1526"), P("1178,1550 1178,1653")
sh_sw = P("1126,1675 1126,1690 1139,1690")
sh_se = P("1178,1677 1178,1690 1162,1690")
pil_n, pil_s = P("1198,680 1234,680 1234,716 1198,716"), P("1198,795 1234,795 1234,831 1198,831")
# --- edges of the broken slabs -----------------------------------------------------------
led_w = P("1139,873 1152,876 1166,880 1182,878 1190,873")
led_e = P("1293,847 1272,856 1251,858 1233,864")
led_h = P("1139,903 1143,898 1153,897 1159,902 1166,903")  # F001
led_c = P("1166,910 1166,903 1166,896 1178,893 1190,890 1196,898 1196,910")
led_d = P("1219,910 1220,900 1226,895 1236,891 1246,898 1254,910")
led_f = P("1297,868 1272,884 1276,902 1280,912")
gap = P("1204,878 1222,875")
# --- boulders of over 9 square yalms that stand free -------------------------------------
rocks = {
    "great-cave": ["970,1180 977,1187 979,1200 974,1210 967,1205 964,1194", "1044,1222 1052,1228 1057,1243 1055,1253 1045,1247 1040,1233",
                   "930,1230 939,1227 947,1231 951,1239 943,1240 934,1235", "1052,1160 1059,1162 1059,1172 1053,1181 1047,1171"],
    "south-hall": ["1294,1399 1297,1406 1290,1421 1283,1417 1285,1407", "1284,1675 1293,1680 1291,1686 1279,1686 1275,1681"],
}

poly = lambda *parts: Polygon([p for part in parts for p in part])
r = lambda pts: pts[::-1]


def hall_end(move):
    sand = poly(move(led_h), move(led_c)[2:], move(P("1219,910")), move(led_d)[1:],
                move(P("1280,912")), r(move(led_f)), move(P("1297,858")), move(led_e), r(move(gap)), r(move(led_w)))
    slabs = [Polygon(move(led_c)), Polygon(move(led_d)), poly(move(led_f), r(move(gh_se[2:])))]
    return sand, slabs


ident = lambda pts: list(pts)
sand_g, slabs_g = hall_end(ident)
sand_s, slabs_s = hall_end(sh)
# the tunnel's south wall meets the square hall 0 px off the shifted corner: same points as sq_s
edge = lambda move: r(move(gap))

fl = {}
arm_w, arm_e, arm_s = P("564,755 564,781"), P("973,755 973,781"), P("754,845 781,845")
fl["west-hall"] = [
    (FB, poly(wh_n[:-1], arm_e, r(wh_se)[1:], r(wh_s)[:-1], r(arm_s), r(wh_sw)[1:-1], r(arm_w), r(wh_w)[1:])),
    (FF, poly(P("564,755"), cap_w, P("564,781"))),
    (FF, poly(P("973,755"), cap_e, P("973,781"))),
    (FF, poly(P("754,845"), cap_s, P("781,845"))),
]
fl["great-hall"] = [(FB, poly(gh_w, gh_e, led_e, r(gap), r(led_w)))] + [(FB, s) for s in slabs_g]
cave = unary_union([
    poly(w2g_n, r(w2g_s)), sand_g,
    poly(cave_e, r(cave_sw), r(cave_nw)),
])
fl["great-cave"] = [(FF, cave)]
fl["square-hall"] = [(FB, poly(sq_n, sq_e, sh(led_e), r(sh(gap)), r(sh(led_w))))] + [(FB, s) for s in slabs_s]
low = unary_union([poly(trem_n, r(trem_s)), sand_s, poly(pass_w, r(pass_e))])
fl["tremors-tunnel"] = [(FF, low)]
fl["south-hall"] = [
    (FB, poly(P("1139,1331 1139,1382 1126,1382 1126,1690 1178,1690 1178,1382 1165,1382 1165,1331"))),
    (FF, poly(P("1139,1331"), cap_n, P("1165,1331")))] + [(FF, Polygon(c)) for c in (ch_ne, ch_me, ch_se, ch_mw, ch_sw, shaft)]
ctx = {"west-hall": (FB, P("500,627 456,627 456,653 500,653")), "great-hall": (FB, P("1523,572 1523,616 1549,616 1549,572")),
       "tremors-tunnel": (FF, trem_ctx), "square-hall": (FF, pass_ctx)}

W = {  # area: (id or None, class, points, closed)
    "west-hall": [("wall-t1d813", B, wh_n), (None, B, wh_w), (None, N, cap_w), (None, B, wh_sw), (None, N, cap_s),
                  (None, B, wh_s), (None, B, wh_se), (None, N, cap_e)],
    "great-hall": [("wall-tf14ea", B, gh_w), ("wall-tf314e", B, gh_e), (None, B, gh_s), (None, N, gh_se),
                   ("wall-td5bae", B, pil_n, 1), ("wall-tf23b4", B, pil_s, 1), ("ledge-1", N, led_w), ("ledge-t33952", N, led_e),
                   ("ledge-t920e5", N, led_c), ("ledge-2", N, led_d), ("ledge-3", N, led_f), ("ledge-7", N, led_h)],
    "great-cave": [("wall-t17786", N, w2g_s), ("wall-t5067a", N, w2g_n), ("wall-t9d54f", N, cave_e), ("wall-t49098", N, cave_nw),
                   ("wall-t4eead", N, cave_sw)],
    "square-hall": [(None, B, sq_n), (None, B, sq_e), (None, B, sq_s), ("wall-t52eca", N, sq_se), ("ledge-4", N, sh(led_w)),
                    ("ledge-tdee9b", N, sh(led_e)), ("ledge-t9f824", N, sh(led_c)), ("ledge-5", N, sh(led_d)),
                    ("ledge-6", N, sh(led_f)), ("ledge-8", N, sh(led_h)), ("wall-t5616f", N, pass_w), ("wall-t2d00b", N, pass_e)],
    "tremors-tunnel": [("wall-tb7386", N, trem_n), ("wall-tf8484", N, trem_s)],
    "south-hall": [("wall-te4155", B, sh_nw), (None, N, cap_n), (None, B, sh_ne), (None, B, sh_w1), (None, B, sh_w2),
                   (None, B, sh_e1), (None, B, sh_e2), (None, B, sh_sw), (None, B, sh_se), ("wall-tda53a", N, ch_ne),
                   ("wall-t6b9be", N, ch_me), (None, N, ch_se), (None, N, ch_mw), (None, N, ch_sw), (None, N, shaft)],
}
for a, rs in rocks.items():
    for s in rs:
        W[a].append((None, N, P(s), 1))
        hole = Polygon(P(s))
        fl[a] = [(c, g.difference(hole)) for c, g in fl[a]]

NAMES = {"west-hall": "West hall", "great-hall": "Great hall", "great-cave": "Great cave", "square-hall": "Square hall",
         "tremors-tunnel": "Tunnel to Cloister of Tremors", "south-hall": "South hall"}


def ring(co):
    pts = [(int(round(x)), int(round(y))) for x, y in list(co)[:-1]]
    return "M" + " L".join(f"{x},{y}" for x, y in pts) + " Z"


COV = ' data-covered="no"'
fl["great-hall"][0] = (FB, fl["great-hall"][0][1].difference(Polygon(pil_n)).difference(Polygon(pil_s)))
out, nf, nw = [], 0, 0
for a, name in NAMES.items():
    out.append(f'<g id="{a}" data-name="{name}">')
    for c, g in fl[a]:
        assert g.geom_type == "Polygon" and g.is_valid, (a, c, g.geom_type, g.is_valid)
        nf += 1
        d = " ".join(ring(q.coords) for q in [g.exterior, *g.interiors])
        out.append(f'<path id="floor-{nf}" class="{c}" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>')
    if a in ("great-hall", "square-hall"):  # F001, ids apart so that the others keep theirs
        pts = led_h + P("1166,910 1139,910")
        i, pts = ("floor-27", pts) if a == "great-hall" else ("floor-28", sh(pts))
        out.append(f'<path id="{i}" class="{FB}" data-layer="floor-L0" d="{ring(pts + pts[:1])}"/>')
    if a in ctx:
        nf += 1
        c, pts = ctx[a]
        out.append(f'<path id="floor-{nf}" class="{c}" data-layer="context"{"" if a == "square-hall" else COV} d="{ring(pts + pts[:1])}"/>')
    for i, c, pts, *closed in W[a]:
        if i is None:
            nw += 1
            i = f"wall-{nw}"
        d = "M" + " L".join(f"{x},{y}" for x, y in pts) + (" Z" if closed else "")
        out.append(f'<path id="{i}" class="{c}" data-layer="walls" d="{d}"/>')
    out.append("</g>")
src = (ROOT / "drawing.svg").read_text()
head = src[: src.index("</defs>") + 7]
(ROOT / "out/drawing.svg").write_text(head + "\n" + "\n".join(out) + "\n</svg>\n")
print(nf, "floors", nw, "own walls")
