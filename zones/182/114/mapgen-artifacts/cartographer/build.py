"""Write out/drawing.svg for 182/114: one line along the inner face of each parapet."""
import re

P = "out/drawing.svg"

# built and broken runs of the outer edge, clockwise; each ends where the next begins
nw_break = [(707, 737), (717, 724), (733, 705), (742, 689), (758, 679)]
outer_a = [(758, 679), (784, 679), (799, 681), (813, 685), (827, 692), (838, 702), (848, 713),
           (855, 727), (859, 741), (861, 756), (861, 807), (963, 807), (963, 611)]
n_end = [(963, 611), (974, 607), (978, 599), (989, 599)]
outer_b = [(989, 599), (989, 679), (1347, 679), (1347, 574)]
ne_end = [(1347, 574), (1361, 574), (1366, 578), (1373, 578)]
outer_c = [(1373, 578), (1373, 1319), (1456, 1319)]
se_end = [(1456, 1319), (1452, 1330), (1443, 1336), (1442, 1345)]
outer_d = [(1442, 1345), (1118, 1345)]
s_end = [(1118, 1345), (1117, 1337), (1112, 1331), (1114, 1319)]
outer_e = [(1114, 1319), (1219, 1319), (1219, 1217), (1117, 1217), (1117, 1294)]
s_break = [(1117, 1294), (1098, 1302), (1085, 1300), (1078, 1306), (1072, 1319), (1072, 1332), (1059, 1345)]
outer_f = [(1059, 1345), (707, 1345), (707, 1191), (835, 1191), (835, 1089), (606, 1089)]
w_end = [(606, 1089), (606, 1081), (601, 1076), (602, 1063)]
outer_g = [(602, 1063), (707, 1063), (707, 737)]
OUTER = [nw_break, outer_a, n_end, outer_b, ne_end, outer_c, se_end, outer_d, s_end, outer_e,
         s_break, outer_f, w_end, outer_g]

open_a = [(733, 833), (1091, 833), (1091, 935), (733, 935)]
open_b = [(861, 961), (963, 961), (963, 1319), (861, 1319)]
open_c = [(989, 1089), (1347, 1089), (1347, 1191), (989, 1191)]
d_break = [(1270, 935), (1254, 945), (1245, 961), (1232, 974), (1219, 993)]
d_1 = [(1219, 993), (1219, 1063), (1117, 1063), (1117, 705), (1219, 705), (1219, 756), (1221, 771),
       (1225, 785), (1232, 799), (1242, 810), (1253, 820), (1267, 827), (1281, 831), (1296, 833),
       (1347, 833), (1347, 935)]
rock_s = [(1347, 929), (1355, 938), (1354, 947), (1348, 950), (1342, 947), (1341, 935)]
d_2 = [(1347, 935), (1270, 935)]
open_d = d_1[:-1] + rock_s + d_2[1:] + d_break[1:-1]
rock_e = [(1323, 1016), (1323, 1025), (1326, 1033), (1334, 1037), (1342, 1033), (1346, 1025),
          (1342, 1017), (1334, 1010)]

obelisks = {"wall-tba949": (779, 751), "wall-ta4a3f": (1291, 751), "wall-t5598b": (1291, 1263), "wall-ta9111": (779, 1263)}
OB = {k: [(x, y), (x + 10, y), (x + 10, y + 10), (x, y + 10)] for k, (x, y) in obelisks.items()}

# earth: at the three breaks, and the patches in the paving
earth = {
    "2": nw_break + [(770, 690), (777, 712), (776, 736), (766, 747), (748, 748), (726, 741)],
    "3": d_break + [(1233, 1000), (1258, 1002), (1277, 1003), (1286, 997), (1289, 968), (1281, 945)],
    "4": s_break + [(1052, 1338), (1053, 1312), (1062, 1291), (1082, 1281), (1101, 1283)],
}


def d(pts, close=False):
    return "M" + " L".join(f"{x},{y}" for x, y in pts) + (" Z" if close else "")


def path(id_, cls, layer, dd, extra=""):
    return f'<path id="{id_}" class="{cls}" data-layer="{layer}" d="{dd}"{extra}/>'


outline = []
for run in OUTER:
    outline += run[:-1]
out = ['<g id="platforms" data-name="Platforms">']
out.append(path("floor-1", "rm-f-floor_built", "floor-L0",
                " ".join(d(p, True) for p in (outline, open_a, open_b, open_c, open_d, rock_e, *OB.values())),
                ' fill-rule="evenodd"'))
for k, p in earth.items():
    out.append(path("floor-" + k, "rm-f-floor_field", "floor-L0", d(p, True)))
B, N = "rm-s-wall_built", "rm-s-wall"
for id_, cls, p in [
    ("wall-t5019e", B, outer_a), ("ledge-1", B, n_end), ("wall-t8b485", B, outer_b),
    ("wall-t7b838", B, ne_end), ("wall-t7c444", B, outer_c), ("wall-tfe352", B, se_end),
    ("wall-t0686b", B, outer_d), ("wall-tfc23a", B, s_end), ("wall-t85f5d", B, outer_e),
    ("wall-t5271a", B, outer_f), ("wall-t604fb", B, w_end), ("wall-tc6023", B, outer_g),
    ("wall-taf909", B, d_1), ("wall-t61f5d", B, d_2),
    ("ledge-tf10a9", N, nw_break), ("ledge-t8cd09", N, s_break), ("ledge-tc57c9", N, d_break),
    ("wall-t03253", N, rock_s)]:
    out.append(path(id_, cls, "walls", d(p)))
for id_, p, cls in [("wall-tfa353", open_a, B), ("wall-ta0103", open_b, B), ("wall-t99243", open_c, B),
                    ("wall-t1aab1", rock_e, N)] + [(k, p, B) for k, p in OB.items()]:
    out.append(path(id_, cls, "walls", d(p, True)))
out.append("</g>")

s = open(P, encoding="utf-8").read()
s = re.sub(r'\n?<g id="platforms".*?</g>', "", s, flags=re.S)
s = s.replace("</svg>", "\n".join(out) + "\n</svg>")
open(P, "w", encoding="utf-8").write(s)
