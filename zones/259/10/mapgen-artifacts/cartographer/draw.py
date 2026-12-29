"""Writes out/drawing.svg: deck floor, deck edges and chamber walls, area by area."""
import re
from shapely.geometry import Polygon, box, LineString, MultiLineString
from shapely.ops import unary_union, linemerge

def P(s): return [tuple(int(v) for v in p.split(',')) for p in s.split()]

SEG_W = P("""951,640 951,736 940,736 940,748 928,748 928,759 865,759 865,735 799,735 799,767 719,767 719,783
703,783 703,881 719,881 719,897 817,897 817,881 847,881 847,911 823,911 823,991 799,991 799,1057 823,1057
823,1137 847,1137 847,1167 817,1167 817,1151 719,1151 719,1167 703,1167 703,1265 719,1265 719,1281 817,1281
817,1265 833,1265 833,1185 865,1185 865,1161 927,1161 927,1185 993,1185 993,1161 1073,1161 1073,1137
1103,1137 1103,1167 1087,1167 1087,1265 1103,1265 1103,1281 1183,1281 1183,1313 1249,1313 1249,1289 1344,1289""")
SEG_E = P("""1344,1271 1231,1271 1231,1295 1201,1295 1201,1265 1217,1265 1217,1185 1249,1185 1249,1119 1225,1119
1225,1056 1236,1056 1236,1044 1248,1044 1248,1004 1236,1004 1236,992 1225,992 1225,801 1249,801 1249,777 1344,777""")
SEG_N = P("""1344,759 1249,759 1249,735 1183,735 1183,801 1207,801 1207,992 1196,992 1196,1004 1184,1004 1184,1015
1121,1015 1121,991 1089,991 1089,911 1073,911 1073,895 993,895 993,863 969,863 969,800 980,800 980,788 992,788
992,748 980,748 980,736 969,736 969,640""")
IN = [P("""817,753 847,753 847,777 928,777 928,788 940,788 940,800 951,800 951,881 975,881 975,911 959,911 959,1009
975,1009 975,1039 945,1039 945,1015 865,1015 865,991 841,991 841,929 865,929 865,863 833,863 833,783 817,783"""),
P("841,1057 865,1057 865,1033 927,1033 927,1057 951,1057 951,1119 927,1119 927,1143 865,1143 865,1119 841,1119"),
P("""993,1025 1073,1025 1073,1009 1103,1009 1103,1033 1184,1033 1184,1044 1196,1044 1196,1056 1207,1056 1207,1137
1231,1137 1231,1167 1201,1167 1201,1151 1121,1151 1121,1119 1055,1119 1055,1143 993,1143 993,1119 969,1119
969,1057 993,1057""")]
HOLES = [P("1104,1184 1120,1184 1120,1168 1144,1168 1144,1208 1104,1208"),
         P("1160,1168 1184,1168 1184,1184 1200,1184 1200,1208 1160,1208"),
         P("1104,1224 1144,1224 1144,1264 1120,1264 1120,1248 1104,1248"),
         P("1160,1224 1200,1224 1200,1248 1184,1248 1184,1264 1160,1264")]
# id, name, chamber, area box (halves of the necks with it)
AREAS = [
 ("north-passage", "North passage", (928,640,992,696), (900,600,1020,704)),
 ("north-platform", "North platform", (904,712,1016,824), (896,704,1020,832)),
 ("northwest-hall", "Northwest hall", (648,712,888,952), (640,704,896,960)),
 ("middle-hall", "Middle hall", (904,840,1144,1080), (896,832,1152,1088)),
 ("west-chamber", "West chamber", (776,968,888,1080), (768,960,896,1088)),
 ("southwest-hall", "Southwest hall", (648,1096,888,1336), (640,1088,896,1344)),
 ("south-chamber", "South chamber", (904,1096,1016,1208), (896,1088,1024,1216)),
 ("southeast-hall", "Southeast hall", (1032,1096,1272,1336), (1024,1088,1280,1344)),
 ("southeast-passage", "Southeast passage", (1288,1248,1344,1312), (1280,1240,1400,1320)),
 ("east-platform", "East platform", (1160,968,1272,1080), (1152,960,1280,1088)),
 ("east-corridor", "East corridor", (1184,840,1248,952), (1176,832,1256,960)),
 ("northeast-chamber", "Northeast chamber", (1160,712,1272,824), (1152,704,1280,832)),
 ("northeast-passage", "Northeast passage", (1288,736,1344,800), (1280,728,1400,808)),
]
NECKS = [(944,696,976,712),(944,824,976,840),(888,752,904,784),(1272,752,1288,784),(1200,824,1232,840),
 (1200,952,1232,968),(1144,1008,1160,1040),(1200,1080,1232,1096),(816,952,848,968),(888,1008,904,1040),
 (816,1080,848,1096),(888,1136,904,1168),(944,1080,976,1096),(1016,1136,1032,1168),(1272,1264,1288,1296)]
CONTEXT = {"north-passage": P("951,604 969,604 969,640 951,640"),
           "northeast-passage": P("1344,759 1380,759 1380,777 1344,777"),
           "southeast-passage": P("1344,1271 1380,1271 1380,1289 1344,1289")}
CUTS = unary_union([LineString([(951,640),(969,640)]), LineString([(1344,759),(1344,777)]), LineString([(1344,1271),(1344,1289)])])

deck = Polygon(SEG_W + SEG_E + SEG_N, IN)
assert deck.is_valid
rock = unary_union([box(*a[2]) for a in AREAS] + [box(*n) for n in NECKS])
assert rock.contains(deck) or rock.covers(deck), deck.difference(rock).wkt
outer = [LineString(r.coords) for r in [rock.exterior, *rock.interiors]]
outer = unary_union(outer).difference(CUTS)
edges = MultiLineString([SEG_W, SEG_E, SEG_N] + [r + r[:1] for r in IN])

def path(c, close=False):
    c = [(round(x), round(y)) for x, y in c]
    out = [c[0]]
    for i in range(1, len(c)):
        if c[i] == out[-1]: continue
        if len(out) > 1 and (out[-1][0]-out[-2][0])*(c[i][1]-out[-1][1]) == (out[-1][1]-out[-2][1])*(c[i][0]-out[-1][0]): out.pop()
        out.append(c[i])
    if out[0] == out[-1]: out.pop(); close = True
    return "M" + " L".join("%d,%d" % p for p in out) + (" Z" if close else "")

def lines(g):
    g = linemerge(g) if g.geom_type != "LineString" else g
    return [g] if g.geom_type == "LineString" else [x for x in g.geoms if x.length > 0]

svg, n = [], 0
def wall(d, kind):
    global n
    n += 1
    return f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
for aid, name, _, b in AREAS:
    B = box(*b)
    svg.append(f'<g id="{aid}" data-name="{name}">')
    fl = deck.intersection(B)
    if aid == "southeast-hall":
        fl = fl.difference(unary_union([Polygon(h) for h in HOLES]))
    for g in ([fl] if fl.geom_type == "Polygon" else fl.geoms):
        d = " ".join(path(r.coords) for r in [g.exterior, *g.interiors])
        n += 1
        svg.append(f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>')
    if aid in CONTEXT:
        svg.append(f'<path id="floor-{900+len(svg)}" class="rm-f-floor_built" data-layer="context" d="{path(CONTEXT[aid], True)}"/>')
    for l in lines(outer.intersection(B)) + lines(edges.intersection(B)):
        svg.append(wall(path(l.coords), "w"))
    if aid == "southeast-hall":
        svg += [wall(path(h, True), "w") for h in HOLES]
    svg.append('</g>')
f = "out/drawing.svg"
s = open(f).read()
head = s[:s.index("</defs>") + 7]
open(f, "w").write(head + "\n" + "\n".join(svg) + "\n</svg>\n")
print(n)
