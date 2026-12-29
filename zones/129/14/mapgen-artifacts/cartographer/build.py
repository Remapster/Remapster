"""Builds out/drawing.svg for 129/14 from hand-simplified lines (heights at -1.2 yalm, rounded off)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "drawing.svg"


def P(s):
    return [tuple(int(v) for v in p.split(",")) for p in s.split()]


# --- pits, clockwise or not, each closed; tips close just past the neck in the wall
PIT_W = P("995,1163 998,1171 1002,1178 1004,1182 1002,1189 1003,1194 1000,1203 992,1201 988,1207 983,1212 971,1215 978,1200 985,1195 986,1188 991,1181 992,1175 995,1170")
PIT_E = P("1054,1205 1055,1199 1058,1192 1060,1184 1064,1181 1063,1173 1068,1164 1080,1151 1061,1158 1053,1167 1047,1165 1047,1172 1043,1179 1046,1185 1045,1191 1050,1196")
PIT_SW = P("1001,1229 1005,1227 1013,1227 1016,1223 1017,1227 1015,1238 1006,1239 998,1239 983,1246 995,1233")
PIT_S = P("1037,1240 1036,1233 1043,1232 1050,1235 1057,1232 1058,1222 1060,1232 1066,1237 1071,1247 1069,1252 1063,1255 1064,1263 1057,1273 1051,1261 1044,1254 1039,1248 1042,1244")
PIT_NE = P("1032,1032 1038,1033 1044,1032 1047,1036 1044,1040 1046,1048 1050,1053 1052,1067 1042,1056 1038,1047 1035,1044 1035,1036")

# --- walls, from the passage mouths to the pits
W_NORTH = P("832,1047 843,1047 859,1043 870,1036 872,1031 870,1015 874,1008 881,1002 891,998 906,1000 921,995 940,985 960,983 973,983 986,986 1005,996 1014,1000 1025,998 1034,1000 1041,991 1045,979 1049,941 1047,935 1039,938 1024,937")
W_NE = P("1024,920 1055,920 1063,929 1067,943 1065,972 1062,985 1053,999 1048,1014 1050,1027 1047,1036")
W_NE_S = P("1038,1047 1029,1050 1015,1050 1008,1046 999,1034 999,1013")
W_INNER = P("999,1013 987,1005 971,1001 949,1001 929,1007 920,1014 922,1027 920,1034 925,1049 934,1062 937,1076 937,1099 941,1115 950,1128 966,1125 975,1120 983,1120 993,1123 1002,1123 1011,1128 1034,1128 1049,1123 1062,1114 1076,1111 1088,1111")
W_WEST = P("832,1065 844,1065 858,1062 873,1053 886,1048 893,1050 906,1049 913,1057 917,1069 919,1100 922,1114 931,1127 936,1142 934,1150 936,1164 944,1174 952,1178 969,1179 979,1183 986,1188")
W_HALL_E = P("1088,1129 1077,1129 1061,1133 1049,1141 1050,1160 1047,1165")
W_HALL_W = P("1000,1203 998,1209 998,1221 1001,1229")
W_SOUTH = P("1015,1238 1018,1241 1028,1242 1037,1240")
W_SE_S = P("1071,1247 1078,1245 1096,1240 1101,1242 1108,1255 1111,1269 1111,1280")
W_SE = P("1128,1280 1128,1268 1126,1254 1117,1241 1112,1226 1114,1217 1113,1206 1104,1194 1096,1190 1079,1189 1069,1185 1064,1181")

# --- rims of the sunken shelves
L_W = P("1002,1178 1005,1175 1011,1174 1014,1181 1012,1188 1014,1196 1008,1200 1000,1203")
L_E = P("1047,1165 1041,1168 1034,1172 1036,1179 1034,1186 1037,1193 1045,1191")
L_S = P("1036,1233 1043,1226 1050,1225 1058,1222 1064,1228 1070,1229 1075,1236 1075,1241 1071,1247")


def arc(ring, a, b, via):
    """The stretch of a closed ring from a to b that passes through via."""
    i = ring.index(a)
    for r in (ring[i:] + ring[:i], (ring[i:] + ring[:i])[:1] + (ring[i:] + ring[:i])[:0:-1]):
        s = r[: r.index(b) + 1]
        if via in s:
            return s
    raise SystemExit(f"no arc {a} {b}")


def chain(*parts):
    out = []
    for p in parts:
        for q in p:
            if not out or out[-1] != q:
                out.append(q)
    if out[0] == out[-1]:
        out.pop()
    return out


outer = chain(
    W_NORTH, W_NE,
    arc(PIT_NE, (1047, 1036), (1038, 1047), (1032, 1032)), W_NE_S, W_INNER,
    W_HALL_E, arc(PIT_E, (1047, 1165), (1064, 1181), (1054, 1205)),
    W_SE[::-1], W_SE_S[::-1],
    arc(PIT_S, (1071, 1247), (1037, 1240), (1058, 1222)), W_SOUTH[::-1],
    arc(PIT_SW, (1015, 1238), (1001, 1229), (1016, 1223)), W_HALL_W[::-1],
    arc(PIT_W, (1000, 1203), (986, 1188), (995, 1163)), W_WEST[::-1],
)

d = lambda pts, z=False: "M" + " L".join(f"{x},{y}" for x, y in pts) + (" Z" if z else "")
WALL = lambda i, p: f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>'
PIT = lambda i, p: f'<path id="{i}" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d(p, True)}"/>'
CTX = lambda i, p: f'<path id="{i}" class="rm-f-floor_field" data-layer="context" d="{d(P(p), True)}"/>'

groups = [
    ("cave-floor", "Cave floor", [
        f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(outer, True)}"/>']),
    ("passages", "Passages", [
        CTX("floor-2", "832,1047 832,1065 814,1061 797,1052 797,1034 814,1043"),
        CTX("floor-3", "1024,920 1024,937 1004,934 988,928 988,909 1006,917"),
        CTX("floor-4", "1088,1111 1088,1129 1106,1131 1122,1130 1122,1113 1106,1113"),
        CTX("floor-5", "1111,1280 1128,1280 1132,1298 1139,1314 1121,1316 1114,1300")]),
    ("north-chambers", "North chambers", [
        WALL("wall-t3a31c", W_NORTH), WALL("wall-ta0648", W_NE), WALL("wall-tb1dfb", W_NE_S),
        WALL("wall-t0b2e0", W_INNER), WALL("wall-t4a9c7", W_WEST), PIT("wall-2", PIT_NE)]),
    ("south-hall", "South hall", [
        WALL("wall-t5ef07", W_HALL_E), WALL("wall-tdd8fb", W_HALL_W), WALL("wall-t3e2d0", W_SOUTH),
        WALL("wall-t0826d", W_SE_S), WALL("wall-tdab92", W_SE),
        WALL("ledge-ta27d2", L_W), WALL("ledge-t6fa73", L_E), WALL("ledge-tee98d", L_S),
        PIT("wall-1", PIT_W), PIT("wall-3", PIT_E), PIT("wall-4", PIT_SW), PIT("wall-tf2ed5", PIT_S)]),
]
head = re.match(r".*?</defs>", (ROOT / "drawing.svg").read_text(), re.S).group(0)
body = "\n".join(f'<g id="{i}" data-name="{n}">\n' + "\n".join(e) + "\n</g>" for i, n, e in groups)
OUT.write_text(f"{head}\n{body}\n</svg>\n")
