"""Writes the groups of out/drawing.svg for map 68/5. Run: ./mgpy scratch/draw.py"""
from itertools import count
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "out" / "drawing.svg"


FLOOR, WALL = count(1), count(1)


def P(s):
    return [tuple(map(int, p.split(","))) for p in s.split()]


# West cavern, clockwise, from passage to passage.
W_NW = P("826,896 824,907 827,921 815,926 790,927 781,931 773,941 768,954 766,970 759,977 759,998 767,1014 "
         "767,1026 772,1043 765,1048 751,1052 736,1050")
W_SW = P("736,1062 752,1064 776,1053 790,1058 822,1059 830,1085 829,1113 828,1117")
W_SE = P("836,1123 841,1118 852,1118 873,1122 885,1116 891,1107 896,1095 901,1062 928,1062")
W_NE = P("928,1050 916,1047 900,1051 897,1036 897,1015 905,1007 905,987 898,970 897,950 893,941 885,934 "
         "872,929 847,924 838,924 838,896")
# The steep edge of the raised bank in the inner corner; its west side is a gentle slope and has no line.
BANK = P("819,1040 823,1037 832,1037 837,1041 842,1045 848,1049 851,1053 848,1062 841,1069 840,1074 835,1079 830,1085")
# East cavern and the east tunnel.
E_S = P("1056,1062 1068,1064 1084,1062 1087,1078 1087,1098 1093,1109 1100,1115 1114,1120 1137,1124 1146,1124 "
        "1146,1152")
E_SE = P("1158,1152 1161,1141 1158,1128 1160,1123 1195,1122 1205,1117 1233,1127 1260,1128 1280,1126 1280,1134 "
         "1274,1152 1275,1159 1281,1164 1286,1158 1293,1134 1291,1110 1287,1093 1287,1075 1294,1062 1294,1054 "
         "1291,1047 1285,1041 1286,1024")
E_E = P("1274,1024 1275,1034 1263,1051 1264,1073 1273,1078 1277,1105 1277,1113 1262,1116 1248,1114 1233,1116 "
        "1212,1108 1217,1090 1217,1079 1225,1071 1225,1050 1217,1034 1213,1004 1232,996 1248,998")
E_N = P("1248,986 1234,984 1205,996 1196,991 1175,991 1167,983 1146,983 1130,990 1110,991 1101,995 1094,1004 "
        "1087,1022 1084,1046 1081,1051 1056,1050")

PILLARS = {
    "west-cavern": [(815, 938), (844, 958), (828, 992), (855, 1015), (884, 1028), (865, 1081)],
    "east-cavern": [(1127, 1037), (1184, 1094), (1136, 1103), (1181, 1018), (1174, 1057), (1111, 1078)],
}
CONTEXT = {
    "west-cavern": [
        ("way-north", "826,896 838,896 838,864 826,864"),
        ("way-east", "928,1050 960,1050 960,1062 928,1062"),
        ("way-west", "736,1050 718,1052 704,1051 704,1063 718,1064 736,1062"),
        ("way-south-west", "828,1117 836,1123 824,1152 805,1138"),
    ],
    "east-cavern": [
        ("way-west", "1056,1050 1024,1050 1024,1062 1056,1062"),
        ("way-south", "1146,1152 1158,1152 1160,1184 1148,1184"),
    ],
    # Both ways lead into one junction of map 68/2, so they are one piece.
    "east-tunnel": [("junction", "1248,986 1266,987 1276,978 1296,978 1296,1000 1287,1008 1286,1024 1274,1024 "
                                 "1274,1008 1266,998 1248,998")],
}


def d(pts, close=False):
    return "M" + " L".join(f"{x},{y}" for x, y in pts) + (" Z" if close else "")


def ring(x, y, r=4):
    """A pillar as a closed eight-sided line on whole px."""
    k = r // 2
    return d([(x - k, y - r), (x + k, y - r), (x + r, y - k), (x + r, y + k),
              (x + k, y + r), (x - k, y + r), (x - r, y + k), (x - r, y - k)], True)


def floor(area, pts):
    holes = "".join(" " + ring(x, y) for x, y in PILLARS.get(area, []))
    return (f'<path id="floor-{next(FLOOR)}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" '
            f'd="{d(pts, True)}{holes}"/>')


def wall(i, pts):
    return f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(pts)}"/>'


def group(area, name, items):
    items = [f'<path id="floor-{next(FLOOR)}" class="rm-f-floor_field" data-layer="context" d="{d(P(s), True)}"/>'
             for i, s in CONTEXT[area]] + items
    items += [f'<path id="wall-{next(WALL)}" class="rm-s-wall" data-layer="walls" d="{ring(x, y)}"/>'
              for x, y in PILLARS.get(area, [])]
    return f'<g id="{area}" data-name="{name}">\n' + "\n".join(items) + "\n</g>\n"


body = group("west-cavern", "West cavern", [
    floor("west-cavern", W_NW + W_SW + W_SE + W_NE),
    wall("wall-t3aa40", W_NW), wall("wall-tca9d4", W_SW), wall("wall-tca9d4.1", W_SE), wall("wall-tb78b4", W_NE),
    wall("ledge-1", BANK)])
body += group("east-cavern", "East cavern", [
    floor("east-cavern", E_S + E_SE + E_E + E_N),
    wall("wall-t28800", E_S), wall("wall-t9a2ad", E_N)])
body += group("east-tunnel", "East tunnel", [wall("wall-t28800.1", E_SE), wall("wall-te5260", E_E + P("1266,998 1274,1008 1274,1024"))])

s = OUT.read_text()
s = s[:s.index("</defs>") + len("</defs>")] + "\n" + body + "</svg>\n"
OUT.write_text(s)
