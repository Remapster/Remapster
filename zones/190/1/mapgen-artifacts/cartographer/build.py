"""Writes the areas of out/drawing.svg from point lists (first round)."""
import re
from shapely.geometry import Polygon, box

OUT = "out/drawing.svg"
NAT, BLT, FLD, FBL = "rm-s-wall", "rm-s-wall_built", "rm-f-floor_field", "rm-f-floor_built"
areas, ids, num = {}, set(), {}


def area(k, name):
    areas[k] = (name, [])


def add(a, layer, cls, d, id_, extra=""):
    assert id_ not in ids, id_
    ids.add(id_)
    import re as _r
    if not _r.match(r"wall-t[0-9a-f]{5}$", id_):
        k = id_.split("-")[0]
        num[k] = num.get(k, 0) + 1
        id_ = f"{k}-{num[k]}"
    areas[a][1].append(f'<path id="{id_}" class="{cls}" data-layer="{layer}" d="{d}"{extra}/>')


def ds(p, close=False):
    q = [p[0]]
    for x in p[1:]:
        if x != q[-1]:
            q.append(x)
    return "M" + " L".join(f"{round(x)},{round(y)}" for x, y in q) + (" Z" if close else "")


def wall(a, id_, p, cls=NAT, layer="walls", close=False):
    add(a, layer, cls, ds(p, close), id_)


def floor(a, id_, g, cls=FLD, layer="floor-L0"):
    gs = [g] if g.geom_type == "Polygon" else [x for x in g.geoms if x.area > 3]
    for n, x in enumerate(gs):
        d = " ".join(ds(list(r.coords)[:-1], True) for r in [x.exterior, *x.interiors])
        add(a, layer, cls, d, id_ if len(gs) == 1 else f"{id_}-{n + 1}")


area("west-caves", "West caves")
area("central-caves", "Central caves")
area("west-chamber", "West chamber")
area("tomb-chamber", "Tomb chamber")
area("south-corridors", "South corridors")
area("northwest-court", "North-west court")
area("northeast-court", "North-east court")
area("southeast-court", "South-east court")
area("east-yard", "East yard")
area("south-court", "South court")

# ---- west caves
w_out = [(858,798),(856,810),(855,838),(852,850),(844,855),(826,856),(812,864),(803,874),(795,890),(791,900),(792,914),(784,930),(789,944),(791,958),(791,970),(787,980),(778,984),(758,984),(742,988),(728,981),(712,974),(698,974),(686,984),(680,1000),(667,1014),(663,1028),(667,1042),(676,1054),(692,1060),(700,1065),(714,1065),(730,1059),(744,1067),(762,1075),(796,1076),(824,1074),(860,1076),(880,1074),(908,1075),(912,1080)]
w_cor_l = [(912,1080),(912,1086),(923,1086),(923,1126),(898,1126),(898,1180)]
w_cor_r = [(908,1180),(908,1136),(933,1136),(933,1086),(944,1086),(944,1071)]
w_in = [(944,1071),(942,1064),(944,1058),(943,1048),(937,1040),(928,1038),(868,1038),(852,1042),(838,1037),(806,1038),(788,1042),(772,1037),(760,1039),(747,1047),(735,1049),(698,1047),(688,1042),(682,1033),(681,1022),(683,1011),(710,1010),(725,1001),(737,999),(762,1001),(836,1000),(848,997),(858,989),(865,975),(872,966),(873,952),(884,939),(904,936),(916,928),(926,920),(934,906),(936,894),(933,882),(926,872),(918,864),(905,857),(886,855),(877,848),(873,838),(872,812),(870,798)]
w_isle = [(828,873),(858,873),(882,872),(906,875),(915,883),(918,894),(917,907),(905,918),(885,922),(870,932),(858,951),(853,972),(842,981),(822,982),(812,975),(809,968),(806,928),(811,911),(809,894),(812,883)]
wall("west-caves", "wall-t887c6", w_out)
wall("west-caves", "wall-td898a", w_in)
wall("west-caves", "wall-t9d9cd", w_isle, close=True)
W = Polygon(w_out + w_cor_l + w_cor_r + w_in, [w_isle])
wB = box(910, 1071, 950, 1182).union(box(890, 1086, 950, 1182))
floor("west-caves", "floor-west-caves", W.difference(wB).difference(box(850, 700, 880, 801)))
floor("south-corridors", "floor-corridor-west", W.intersection(wB), FBL)
wall("south-corridors", "wall-corridor-west-1", w_cor_l, BLT)
wall("south-corridors", "wall-corridor-west-2", w_cor_r, BLT)

# ---- central caves
c_a = [(1173,599),(1168,609),(1174,626),(1175,648),(1171,658),(1144,663),(1128,672),(1118,687),(1112,702),(1114,716),(1124,730),(1146,743),(1164,747),(1174,757),(1175,777),(1171,787),(1160,790),(1144,791),(1126,796),(1104,787),(1082,779),(1075,774),(1073,754),(1069,742),(1069,729),(1060,721),(1046,718),(1014,719),(1001,723),(986,724),(977,734),(975,752),(974,798),(977,812),(973,824),(975,838),(983,850),(992,848),(1004,848),(1010,840),(1011,806),(1009,788),(1011,770),(1012,756),(1018,754),(1034,754),(1038,758),(1039,782),(1042,800),(1048,830),(1051,854),(1062,878),(1063,902),(1052,914),(1038,919),(1018,919),(1004,932),(986,940),(975,955),(974,974),(968,981),(963,985)]
t1a = [(963,985),(963,989),(957,989),(957,973),(896,973),(896,1011),(957,1011),(957,995),(963,995),(963,1004)]
c_b = [(963,1004),(994,1004),(1002,991),(1009,978),(1010,946),(1015,937),(1034,937),(1050,932),(1066,925),(1082,920),(1104,920),(1130,928),(1144,925),(1160,920),(1171,931),(1176,948),(1176,970),(1170,979),(1160,984),(1120,985),(1102,981),(1080,985),(1066,997),(1050,1003),(1039,1018),(1038,1036),(1036,1044),(1027,1050)]
t2a = [(1027,1050),(1027,1052),(1021,1052),(1021,1037),(960,1037),(960,1075),(1021,1075),(1021,1060),(1027,1060),(1027,1068)]
c_c = [(1027,1068),(1057,1068),(1068,1051),(1074,1034),(1074,1008),(1078,1003),(1103,999),(1120,1007),(1134,1003),(1160,1001),(1236,1000),(1250,998)]
c_d = [(1250,986),(1232,984),(1208,983),(1196,976),(1194,955),(1190,938),(1180,918),(1177,902),(1177,884),(1168,873),(1156,870),(1138,872),(1124,867),(1106,865),(1094,869),(1078,873),(1068,857),(1066,838),(1067,819),(1094,818),(1110,809),(1140,808),(1200,807),(1226,809),(1237,820),(1240,840),(1252,854),(1261,872),(1274,882),(1293,882),(1294,900),(1285,913),(1287,928),(1282,938),(1286,946)]
h_l = [(1286,946),(1297,951),(1302,960),(1302,1032),(1300,1038)]
c_e = [(1300,1038),(1290,1047),(1268,1050),(1256,1046),(1247,1040),(1232,1047),(1210,1048),(1190,1052),(1174,1045),(1157,1038),(1120,1038),(1110,1041),(1104,1050),(1105,1062),(1104,1071)]
e_cor_l = [(1104,1071),(1104,1086),(1116,1086),(1116,1136),(1141,1136),(1141,1180)]
e_cor_r = [(1150,1180),(1150,1126),(1125,1126),(1125,1086),(1136,1086),(1137,1079)]
c_f = [(1137,1079),(1144,1074),(1158,1074),(1174,1065),(1206,1064),(1250,1063),(1266,1067),(1288,1064),(1300,1056),(1308,1051),(1316,1038)]
h_r = [(1316,1038),(1319,1030),(1320,1014),(1324,1000),(1350,1000),(1360,997),(1370,989),(1375,984),(1380,976),(1384,968)]
c_g = [(1384,968),(1385,956),(1380,944),(1368,931),(1350,921),(1338,918),(1330,904),(1330,884),(1326,876),(1322,857),(1311,848),(1302,847),(1294,851),(1288,846),(1263,846),(1257,838),(1254,819),(1242,803),(1226,793),(1212,791),(1200,787),(1193,776),(1194,753),(1202,745),(1232,744),(1250,742)]
c_h = [(1250,730),(1228,728),(1164,728),(1143,725),(1131,713),(1130,698),(1136,687),(1150,681),(1200,681),(1246,679),(1264,683),(1284,681),(1300,672),(1309,661),(1313,648),(1321,640),(1323,626),(1334,617),(1358,614),(1378,623),(1396,618),(1416,617),(1430,609),(1440,597),(1448,582),(1450,564),(1462,553),(1489,552)]
c_i = [(1489,535),(1462,537),(1449,545),(1442,554),(1432,574),(1431,586),(1424,595),(1410,599),(1376,601),(1358,597),(1336,600),(1320,609),(1314,620),(1304,635),(1303,650),(1290,662),(1266,665),(1248,656),(1234,662),(1208,663),(1196,657),(1192,646),(1191,612),(1192,599)]
i_out = [(1364,946),(1356,938),(1334,935),(1318,922),(1310,921),(1302,930),(1306,939),(1314,939),(1316,946)]
i_hid = [(1316,946),(1320,955),(1320,974),(1324,984),(1350,984),(1360,978),(1367,966),(1366,952),(1364,946)]
for id_, p in (("wall-t6dc44", c_a), ("wall-t6b1b2", c_b), ("wall-tf0d0b", c_c), ("wall-t5cd98", c_d),
               ("wall-tda7d1", c_e), ("wall-tef666", c_f), ("wall-t559db", c_g), ("wall-tb8f4d", c_h),
               ("wall-t3c307", c_i), ("wall-tf5e01", i_out)):
    wall("central-caves", id_, p)
C = Polygon(c_a + t1a + c_b + t2a + c_c + c_d + h_l + c_e + e_cor_l + e_cor_r + c_f + h_r + c_g + c_h + c_i,
            [i_out + i_hid[1:-1]])
assert C.is_valid and W.is_valid
b1, b2, b3 = box(890, 970, 963, 1014), box(955, 1030, 1027, 1080), box(1100, 1071, 1138, 1182).union(box(1100, 1086, 1160, 1182))
east = box(1247, 725, 1260, 745).union(box(1247, 980, 1260, 1000))
cc = C.difference(b1).difference(b2).difference(b3).difference(east)
floor("central-caves", "floor-central-caves", cc)
floor("west-chamber", "floor-west-chamber", C.intersection(b1), FBL)
floor("tomb-chamber", "floor-tomb-chamber", C.intersection(b2), FBL)
floor("south-corridors", "floor-corridor-east", C.intersection(b3), FBL)
wall("south-corridors", "wall-corridor-east-1", e_cor_l, BLT)
wall("south-corridors", "wall-corridor-east-2", e_cor_r, BLT)
wall("west-chamber", "wall-td361d", t1a, BLT)
wall("tomb-chamber", "wall-tdd1aa", t2a, BLT)
wall("southeast-court", "wall-t008c6", h_l, layer="walls-hidden")
wall("southeast-court", "wall-tb5b50", h_r, layer="walls-hidden")
wall("southeast-court", "wall-t83cca", i_hid, layer="walls-hidden")


# ---- courts
def court(a, r, plat, well, bar, foot, mouths, extra):
    """r: walls; plat: paving; well: stair opening; bar: ground over the stair; foot: the stair at the caves' end"""
    stair = well.union(bar).union(foot)
    lay = "floor-L1" if a == "southeast-court" else "floor-L0"
    floor(a, f"floor-{a}", r.difference(plat).difference(well.union(bar)), layer=lay)
    floor(a, f"floor-{a}-platform", plat.difference(well.union(bar)), FBL, lay)
    floor(a, f"floor-{a}-stair", stair, FBL)
    floor(a, f"floor-{a}-over-stair", bar.difference(plat), layer="floor-L1")
    floor(a, f"floor-{a}-platform-over-stair", bar.intersection(plat), FBL, "floor-L1")


court("northwest-court", box(818,674,910,798), box(849,752,880,783), box(858,762,870,774), box(858,774,870,798), box(858,798,870,801), None, None)
court("northeast-court", box(1250,690,1374,782), box(1265,720,1296,751), box(1274,730,1286,742), box(1250,730,1274,742), box(1247,730,1250,742), None, None)
court("southeast-court", box(1250,946,1374,1038), box(1265,977,1296,1007), box(1274,986,1286,998), box(1250,986,1274,998), box(1247,986,1250,998), None, None)

a = "northwest-court"
wall(a, "wall-te1cba", [(888,674),(910,674),(910,798),(870,798)])
wall(a, "wall-nw-west", [(858,798),(818,798),(818,674),(873,674)])
wall(a, "wall-nw-inner-1", [(818,724),(856,724),(856,698)])
wall(a, "wall-nw-inner-2", [(910,724),(872,724),(872,698)])
wall(a, "wall-tf302c", [(834,784),(834,741),(894,741),(894,784)])
wall(a, "wall-nw-stair", [(858,762),(858,774),(870,774),(870,762)], BLT)
wall(a, "wall-nw-under-1", [(858,774),(858,798)], BLT, "walls-hidden")
wall(a, "wall-nw-under-2", [(870,774),(870,798)], BLT, "walls-hidden")
add(a, "context", FLD, ds([(873,628),(888,628),(888,674),(873,674)], True), "floor-exit-z5a0", ' data-covered="no"')

for a, dy, t_in in (("northeast-court", 0, "wall-t0797f"), ("southeast-court", 256, "wall-t9514a")):
    s = "ne" if dy == 0 else "se"
    p = lambda *q: [(x, y + dy) for x, y in q]
    north = p((1250,730),(1250,690),(1374,690))
    south = p((1250,742),(1250,782),(1374,782))
    if dy == 0:
        wall(a, "wall-ne-north", north + [(1374,744)])
        wall(a, "wall-ne-south", south + [(1374,760)])
    else:
        wall(a, "wall-se-north", north + [(1374,968)])
        wall(a, "wall-se-south", south + [(1374,984)])
    wall(a, t_in, p((1265,706),(1307,706),(1307,766),(1265,766)))
    wall(a, f"wall-{s}-inner-1", [(1324,690 + dy),(1324,727 if dy == 0 else 984),(1350,727 if dy == 0 else 984)])
    wall(a, f"wall-{s}-inner-2", [(1350,744 if dy == 0 else 1000),(1324,744 if dy == 0 else 1000),(1324,782 + dy)])
    wall(a, f"wall-{s}-stair", p((1286,730),(1274,730),(1274,742),(1286,742)), BLT)
    wall(a, f"wall-{s}-under-1", p((1250,730),(1274,730)), BLT, "walls-hidden")
    wall(a, f"wall-{s}-under-2", p((1250,742),(1274,742)), BLT, "walls-hidden")

# ---- east yard
y_out = [(1374,744),(1472,744),(1472,984),(1374,984)]
y_in = [(1374,968),(1408,968),(1408,760),(1374,760)]
wall("east-yard", "wall-t86de0", y_out)
wall("east-yard", "wall-ta24cd", y_in)
Y = Polygon(y_out + y_in)
over = box(1374, 968, 1390, 984)
floor("east-yard", "floor-east-yard", Y.difference(over))
floor("east-yard", "floor-east-yard-over-tunnel", over, layer="floor-L1")

# ---- south court
a = "south-court"
cliff = [(908,1180),(926,1182),(948,1180),(968,1182),(990,1180),(1010,1182),(1024,1180),(1050,1182),(1072,1180),(1094,1182),(1118,1181),(1141,1180)]
wall(a, "wall-t3e73b", cliff)
wall(a, "wall-south-court", [(898,1180),(892,1180),(892,1312),(1156,1312),(1156,1180),(1150,1180)])
S = Polygon([(892,1180),(898,1180)] + cliff + [(1150,1180),(1156,1180),(1156,1312),(892,1312)])
plat = box(945, 1233, 972, 1260)
floor(a, "floor-south-court", S.difference(plat))
floor(a, "floor-south-court-platform", plat, FBL)
wall(a, "wall-sw-outer", [(1006,1271),(1006,1199),(911,1199),(911,1294),(1006,1294),(1006,1285)])
wall(a, "wall-t94271", [(951,1215),(927,1215),(927,1278),(990,1278),(990,1215),(966,1215)])
wall(a, "wall-sw-link", [(911,1247),(927,1247)])
wall(a, "wall-middle", [(1006,1247),(1042,1247)])
wall(a, "wall-se-outer", [(1114,1294),(1042,1294),(1042,1199),(1138,1199),(1138,1294),(1129,1294)])
wall(a, "wall-tfeb9b", [(1082,1215),(1058,1215),(1058,1278),(1121,1278),(1121,1215),(1097,1215)])
wall(a, "wall-se-link", [(1115,1199),(1115,1215)])
wall(a, "wall-middle-north", [(1024,1180),(1024,1193)])
wall(a, "wall-middle-south", [(1024,1300),(1024,1312)])

# ---- exits from the caves
floor("central-caves", "floor-exit-z5a2", Polygon([(1173,599),(1177,590),(1175,578),(1175,563),(1193,563),(1193,578),(1194,592),(1192,599)]), layer="context")
floor("central-caves", "floor-exit-z5a4", Polygon([(1489,535),(1502,529),(1510,531),(1521,538),(1530,536),(1549,536),(1549,552),(1524,554),(1506,550),(1489,552)]), layer="context")

s = open(OUT).read()
head = s[:s.index("</defs>") + 7]
body = "\n".join(f'<g id="{k}" data-name="{n}">\n' + "\n".join(v) + "\n</g>" for k, (n, v) in areas.items())
open(OUT, "w").write(head + "\n" + body + "\n</svg>\n")
print(len(ids), "shapes")
