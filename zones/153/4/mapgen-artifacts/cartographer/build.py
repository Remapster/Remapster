"""Builds out/drawing.svg from the hand-simplified traced lines: walls and floor share every point."""
import re

W = {}  # id -> (area, points)


def wall(i, area, s):
    W[i] = (area, [tuple(map(int, p.split(","))) for p in s.split()])


# outer ring, from Dragon's Aery west side round by the west
wall("wall-t8b21f", "aery-tunnel", "1134,681 1138,693 1141,713 1132,722 1132,732 1127,744 1126,760 1131,770 1143,798 1145,806 1139,822 1138,845 1143,862 1144,877 1129,882 1116,890")
wall("wall-t61566", "aery-tunnel", "1116,890 1101,883 1083,881 1069,872 1055,873 1040,876 1037,868")
wall("wall-ta9a5d", "north-chamber", "1037,868 1038,858 1038,828 1036,824 1043,816 1046,806 1041,795 1031,786 1034,774 1019,756 1020,746 1030,743 1030,722 1027,700 1030,682 1013,653 983,640 946,638 925,641")
wall("wall-t6660c", "north-chamber", "925,641 908,654 900,669 894,690 896,711 890,725 890,743 899,747 903,756 886,774 889,787 878,799 874,809 882,818 884,839 875,851 873,863 882,871")
wall("wall-tc6bab", "north-crossing", "882,871 891,884 896,896 897,910 906,921 913,920 918,913 930,914 936,911 966,910 979,933 993,930 999,941 1011,941 1011,962 1014,977 1011,998 1015,1007")
wall("wall-ta4569", "south-crossing", "1015,1007 1010,1008 999,1005 992,997 972,1009 954,1012 942,1003 931,1000 914,1010 904,1020 877,1027 867,1039 876,1048")
wall("wall-t4ce38", "west-chamber", "876,1048 878,1063 882,1081 882,1099 858,1116 851,1131 851,1149 859,1162 870,1179 887,1181 882,1194 882,1223 878,1240 869,1268 881,1278 902,1283 923,1294 931,1305 943,1300 952,1292 971,1294 989,1289 1007,1289 1012,1296")
wall("wall-t4ddb8", "south-tunnel", "1012,1296 1012,1304 1020,1316 1012,1331 1012,1344")
# the open south end lies between these two
wall("wall-tc3bdd", "south-tunnel", "1038,1344 1036,1338 1045,1326 1049,1315 1040,1307 1038,1298 1031,1293 1025,1280 1025,1269 1018,1258 1007,1251 1001,1260 980,1263 965,1271 952,1267 934,1276 920,1267 905,1264")
wall("wall-t675f2", "west-chamber", "905,1264 903,1245 911,1230 909,1210 906,1190 914,1186 939,1179 950,1173 959,1154 964,1136 943,1113 928,1107 917,1108 911,1095 910,1074 905,1058 907,1038 920,1037 934,1028 951,1037 979,1040 978,1050 994,1056 988,1067 995,1075 1010,1082 1015,1094 1006,1112 1007,1130 1000,1137 1000,1145 1008,1150 1029,1153 1040,1163 1058,1176 1072,1171 1081,1164 1101,1165 1107,1171 1123,1183 1128,1176 1138,1174 1142,1197 1139,1222 1141,1239 1145,1248 1156,1247 1167,1211 1174,1199 1172,1187 1173,1174")
wall("wall-t538f2", "south-east-chamber", "1173,1174 1181,1159 1195,1166 1210,1164 1214,1145 1212,1134 1211,1114 1205,1108 1200,1113 1203,1122 1200,1144 1164,1138 1157,1132 1165,1122 1161,1114 1166,1079 1170,1060 1171,1047 1178,1045 1179,1038 1169,1026 1134,1018 1116,1000 1095,1012 1053,1011 1044,1008 1043,1000 1046,977")
wall("wall-t9380c", "north-crossing", "1046,977 1040,966 1038,954 1040,946 1053,925 1044,919 1042,907")
wall("wall-t93c19.1", "aery-tunnel", "1042,907 1055,905 1088,909 1094,908 1116,920 1136,905 1150,898 1166,895 1178,886 1179,880")
wall("wall-t11c58", "aery-tunnel", "1179,880 1172,870 1165,840 1165,825 1174,809 1161,784 1150,754 1158,742 1166,717 1166,691 1162,681")
# the rock between the north chamber and the north crossing, and the one east of the south crossing
wall("wall-t93c19.2", "north-crossing", "1011,883 1011,865 1018,849 1011,839 1011,820 1021,814 1011,797 1013,784 1006,775 1002,762 985,759 972,770 947,771 930,752 919,757 916,771 907,784 908,797 899,814 909,819 908,842 899,861 908,869 912,887 923,890 949,882 981,886 995,882 1004,889 1011,883")
wall("wall-t0dcca", "south-east-chamber", "1036,1038 1048,1038 1061,1035 1067,1029 1081,1036 1103,1038 1119,1030 1125,1038 1141,1039 1146,1062 1138,1079 1138,1107 1143,1121 1131,1127 1135,1142 1114,1147 1096,1140 1076,1140 1063,1148 1048,1139 1033,1136 1029,1124 1038,1099 1036,1078 1030,1068 1038,1056 1031,1047 1036,1038")
wall("ledge-t93c19", "north-crossing", "1011,883 1022,888 1042,907")
wall("ledge-tc6bab", "south-crossing", "1015,1007 1032,1027 1036,1038")

OUTER = ["wall-t8b21f", "wall-t61566", "wall-ta9a5d", "wall-t6660c", "wall-tc6bab", "wall-ta4569", "wall-t4ce38",
         "wall-t4ddb8", "wall-tc3bdd", "wall-t675f2", "wall-t538f2", "wall-t9380c", "wall-t93c19.1", "wall-t11c58"]
ring = []
for i in OUTER:
    for p in W[i][1]:
        if not ring or ring[-1] != p:
            ring.append(p)

CONTEXT = {
    "floor-2": ("aery-tunnel", "1162,681 1161,673 1163,656 1177,653 1191,645 1204,653 1216,654 1216,626 1210,628 1198,620 1188,616 1157,637 1139,640 1132,644 1125,654 1133,663 1134,681"),
    "floor-3": ("south-tunnel", "1012,1344 1038,1344 1039,1355 1031,1367 1039,1380 1040,1392 1010,1392 1009,1382 1001,1370 1010,1353"),
}


def area2(r):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:] + r[:1]))


def d(pts, close=False):
    return "M" + " L".join(f"{x},{y}" for x, y in pts) + (" Z" if close else "")


holes = []
for i in ("wall-t93c19.2", "wall-t0dcca"):
    r = W[i][1][:-1]
    if area2(r) * area2(ring) > 0:
        r = r[::-1]
    holes.append(d(r, True))

NAMES = {"tunnels": "Tunnels", "north-chamber": "North chamber", "aery-tunnel": "Tunnel to Dragon's Aery",
         "north-crossing": "North crossing", "south-crossing": "South crossing", "west-chamber": "West chamber",
         "south-east-chamber": "South-east chamber", "south-tunnel": "South tunnel"}
out = []
for a, n in NAMES.items():
    out.append(f'<g id="{a}" data-name="{n}">')
    if a == "tunnels":
        out.append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(ring, True)} {" ".join(holes)}"/>')
    for i, (ar, s) in CONTEXT.items():
        if ar == a:
            out.append(f'<path id="{i}" class="rm-f-floor_field" data-layer="context" data-covered="no" d="{d([tuple(map(int, p.split(","))) for p in s.split()], True)}"/>')
    for i, (ar, pts) in W.items():
        if ar == a:
            closed = pts[0] == pts[-1]
            out.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(pts[:-1] if closed else pts, closed)}"/>')
    out.append("</g>")

src = open("drawing.svg", encoding="utf-8").read()  # the untouched start: canvas and styles
head = src[:src.index("</defs>") + 7]
open("out/drawing.svg", "w", encoding="utf-8").write(head + "\n" + "\n".join(out) + "\n</svg>\n")
