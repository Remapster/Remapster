"""Writes out/drawing.svg from the lines below (first drawing of 93/7)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "drawing.svg"


def pts(s):
    return [tuple(int(c) for c in p.split(",")) for p in s.split()]


W = {}  # id -> (area, points, closed)


def wall(area, id_, s, closed=False):
    W[id_] = (area, pts(s), closed)


# --- outer ring, walls beside rock and sand: natural -----------------------
wall("hall", "wall-tbef44", "934,938 942,937 950,937")
wall("hall", "wall-1", "957,937 963,941 974,940 985,940 989,937")
wall("hall", "wall-2", "996,937 999,940 1011,940 1022,941 1027,937")
wall("hall", "wall-3", "1034,937 1042,937 1051,938")
wall("hall", "wall-t9c85a", "1051,938 1050,958 1052,965 1051,976 1054,980 1053,988")
wall("east-tunnel", "wall-tcd481",
     "999,1056 1018,1056 1022,1068 1027,1074 1033,1077 1049,1080 1049,1092 1043,1100 1040,1114 1042,1120 1040,1128 "
     "1047,1132 1066,1133 1073,1137 1085,1133 1119,1134 1128,1133 1144,1127 1164,1127 1173,1124 1185,1112 "
     "1190,1104 1191,1097 1191,1070 1207,1063 1232,1064 1237,1074 1253,1075 1265,1070 1270,1061 1268,1048 "
     "1261,1041 1246,1040 1237,1042 1227,1051 1208,1051 1185,1058 1162,1050 1141,1048 1128,1036 1125,1005 "
     "1111,990 1097,986 1083,986 1053,988")
wall("south-tunnel", "wall-td2ba9",
     "901,1190 914,1190 929,1177 934,1167 935,1141 941,1127 978,1126 985,1121 995,1110 999,1100 999,1056")
wall("south-west", "wall-t0c940",
     "768,1190 779,1191 795,1202 794,1228 786,1242 774,1243 770,1248 774,1253 787,1255 794,1274 801,1276 806,1272 "
     "799,1250 800,1239 806,1223 806,1203 823,1191 841,1189 859,1183 869,1183 884,1189 901,1190")
wall("west-chamber", "wall-t0ec54",
     "795,1088 793,1094 787,1102 785,1124 791,1132 810,1133 816,1137 825,1133 843,1135 855,1145 857,1150 857,1171 "
     "843,1177 821,1178 814,1167 800,1165 788,1168 781,1178 768,1178")
wall("west-chamber", "wall-t3c2f9",
     "955,1056 954,1061 950,1065 931,1070 926,1075 922,1088 922,1096 929,1113 930,1121 923,1140 921,1160 917,1168 "
     "910,1175 902,1178 883,1177 870,1171 870,1155 876,1139 879,1122 879,1112 873,1107 857,1107 847,1104 843,1108 "
     "823,1107 807,1097 806,1088")
wall("hall", "wall-t72d90", "929,1001 932,1008 936,1012 935,1030 936,1036 935,1048 938,1054 947,1056 955,1056")
wall("west-tunnel", "wall-t98704", "870,1024 871,1016 874,1009 880,1003 886,999 905,999 929,1001")
wall("west-tunnel", "wall-tf32c8", "931,988 901,986 884,986 877,987 868,994 860,1004 858,1012 858,1024")
wall("hall", "wall-t1f69d", "934,938 935,958 932,966 934,975 930,979 931,988")

# --- rock between the ways --------------------------------------------------
wall("south-tunnel", "wall-te6b97",
     "986,1056 986,1093 983,1101 977,1109 970,1113 942,1114 935,1099 935,1080 950,1077 957,1074 962,1068 966,1056",
     True)
# the big one: tunnel side, chamber side, hall side
wall("east-tunnel", "wall-t4b232",
     "1160,1063 1137,1062 1130,1059 1119,1049 1113,1036 1113,1015 1108,1006 1097,999 1072,999 1056,1001 1053,1001")
wall("east-tunnel", "wall-tcb962",
     "1160,1063 1177,1069 1178,1092 1175,1102 1164,1112 1149,1113 1140,1112 1121,1106 1101,1106 1085,1108 "
     "1079,1107 1063,1097 1060,1078 1055,1072 1034,1064 1031,1060 1031,1056 1036,1052 1041,1043 1040,1033")
wall("hall", "wall-t10e7f", "1053,1001 1053,1008 1046,1014 1047,1021 1040,1026 1040,1033")

# --- ledges round the four mounds, natural ----------------------------------
wall("hall", "ledge-1", "947,937 945,950 947,962 945,971 939,975 934,975")
wall("hall", "ledge-t813ad", "963,941 962,954 960,965 966,978 976,982 983,976 985,964 984,953 985,940")
wall("hall", "ledge-tfc8f8", "999,940 1000,953 999,964 1001,976 1008,982 1018,978 1024,965 1022,954 1022,941")
wall("hall", "ledge-2", "1037,937 1039,950 1037,962 1039,971 1045,975 1051,976")
# the bank west of the west deck
wall("hall", "ledge-3", "936,1036 942,1034 947,1031")

NATURAL = list(W)

# --- built: bridge, decks, landings, flights --------------------------------
wall("bridge", "ledge-t8bdc3", "931,983 936,983 942,989 1038,989 1043,984 1053,984")
wall("bridge", "ledge-tb8adc", "932,1008 936,1004 942,1000 1040,1000 1041,1005 1045,1008 1053,1008")
wall("decks", "ledge-t9d73d", "947,1056 947,1031 982,1031")
wall("decks", "ledge-4", "982,1056 982,1029 1001,1029")
wall("decks", "ledge-5", "991,1036 1001,1036 1001,1056")
wall("decks", "ledge-6", "980,1022 1011,1022 1011,1036 1001,1036")
wall("decks", "ledge-te3c01", "1011,1033 1040,1033")
wall("decks", "ledge-t67fee", "968,1031 968,1015 988,1015")
wall("decks", "ledge-t7d84b", "980,1008 990,1008 993,1006 1002,1004 1007,1008 1007,1022")

HIDDEN = [
    ("bridge", "wall-4", "942,989 942,994 942,1000"),
    ("bridge", "wall-5", "1038,989 1037,995 1040,1000"),
    ("decks", "wall-6", "982,1041 1001,1041"),
    ("decks", "wall-7", "982,1050 1001,1050"),
]


def ring(*ids):
    out = []
    for i in ids:
        rev = i.startswith("-")
        p = W[i.lstrip("-")][1]
        for q in (p[::-1] if rev else p):
            if not out or out[-1] != q:
                out.append(q)
    if out[0] == out[-1]:
        out.pop()
    return out


def area2(r):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:] + r[:1]))


def d(p, closed=False):
    return "M" + " L".join(f"{x},{y}" for x, y in p) + (" Z" if closed else "")


# The mounds are floor, as on 93/3 and 93/5 (F003, against F001).
outer = ring("wall-tbef44", "wall-1", "wall-2", "wall-3", "wall-t9c85a", "-wall-tcd481", "-wall-td2ba9",
             "-wall-t0c940", "-wall-t0ec54", "-wall-t3c2f9", "-wall-t72d90", "-wall-t98704",
             "-wall-tf32c8", "-wall-t1f69d")
# The rock west of the west deck is no floor (F002): the edge follows the deck and ledge-3 there.
i, j = outer.index((947, 1056)), outer.index((936, 1036))
outer[i + 1:j] = pts("947,1031 942,1034")
holes = [ring("wall-te6b97"), ring("wall-t4b232", "wall-t10e7f", "-wall-tcb962")]
s = 1 if area2(outer) > 0 else -1
holes = [h if area2(h) * s < 0 else h[::-1] for h in holes]

F, B = "rm-f-floor_field", "rm-f-floor_built"
FLOORS = [
    ("ground", "floor-1", "floor-L0", F, " ".join(d(r, True) for r in [outer] + holes)),
    ("decks", "floor-2", "floor-L0", B, d(pts("947,1031 982,1031 982,1056 947,1056"), True)),
    ("decks", "floor-3", "floor-L0", B,
     d(pts("1001,1036 1011,1036 1011,1033 1040,1033 1041,1043 1036,1052 1031,1056 1001,1056"), True)),
    ("decks", "floor-4", "floor-L0", B,
     d(pts("968,1015 977,1015 977,1008 990,1008 993,1006 1002,1004 1007,1008 1007,1022 1011,1022 1011,1036 "
           "982,1036 982,1031 968,1031"), True)),
    ("decks", "floor-5", "floor-L1", B, d(pts("982,1029 991,1029 991,1036 1001,1036 1001,1056 982,1056"), True)),
    ("bridge", "floor-6", "floor-L1", B,
     d(pts("931,983 936,983 942,989 1038,989 1043,984 1053,984 1053,1008 1045,1008 1041,1005 1040,1000 942,1000 936,1004 "
           "932,1008"), True)),
]
# under the deck of 93/6 (F004)
COVERED = {"floor-10": "yes", "floor-11": "yes", "floor-12": "yes"}
CONTEXT = [
    ("passages", "floor-7", "858,1024 870,1024 870,1044 860,1061 848,1065 844,1051 852,1048 858,1038"),
    ("passages", "floor-8", "795,1088 795,1075 799,1062 797,1052 812,1052 811,1062 806,1072 806,1088"),
    ("passages", "floor-9", "768,1178 757,1178 750,1171 743,1163 732,1169 739,1181 749,1189 768,1190"),
    # three tunnels behind the gates (map 93/17), not the hall of the game map
    ("passages", "floor-10", "950,937 957,937 960,926 957,917 943,909 943,898 930,898 930,912 934,919 946,924 947,930"),
    ("passages", "floor-11", "989,937 986,930 986,900 998,900 998,930 996,937"),
    ("passages", "floor-12",
     "1034,937 1027,937 1024,926 1027,917 1041,909 1041,898 1054,898 1054,912 1050,919 1038,924 1037,930"),
]
AREAS = [("ground", "Tunnel and hall floor"), ("passages", "Passages"), ("hall", "Hall"), ("decks", "Decks"),
         ("bridge", "Bridge"), ("west-tunnel", "West tunnel"), ("east-tunnel", "East tunnel"),
         ("south-tunnel", "South tunnel"), ("west-chamber", "West chamber"), ("south-west", "South-west tunnel")]

body = []
for a, name in AREAS:
    body.append(f'<g id="{a}" data-name="{name}">')
    for ar, i, p in CONTEXT:
        if ar == a:
            body.append(f'<path id="{i}" class="{F}" data-layer="context" data-covered="{COVERED.get(i, 'no')}" d="{d(pts(p), True)}"/>')
    for ar, i, layer, c, path in FLOORS:
        if ar == a:
            body.append(f'<path id="{i}" class="{c}" data-layer="{layer}" d="{path}"/>')
    for i, (ar, p, closed) in W.items():
        if ar == a:
            c = "rm-s-wall" if i in NATURAL else "rm-s-wall_built"
            body.append(f'<path id="{i}" class="{c}" data-layer="walls" d="{d(p, closed)}"/>')
    for ar, i, p in HIDDEN:
        if ar == a:
            body.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls-hidden" d="{d(pts(p))}"/>')
    body.append("</g>")

head = (ROOT / "drawing.svg").read_text().split("</defs>")[0] + "</defs>\n"
OUT.write_text(head + "\n".join(body) + "\n</svg>\n")
print("wrote", OUT, len(body))
