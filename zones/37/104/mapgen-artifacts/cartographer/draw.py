"""Write the floorplan of 37/104 into out/drawing.svg (whole px, built walls)."""
import re, sys
from shapely.geometry import Polygon
from shapely.ops import unary_union

CX = 864


def mir(pts):
    return [(2 * CX - x, y) for x, y in pts]


def path(pts, close=False):
    return "M" + " L".join(f"{x},{y}" for x, y in pts) + (" Z" if close else "")


def wall(i, d, extra=""):
    return f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{extra} d="{d}"/>'


def floor(i, lv, poly):
    pts = [(round(x), round(y)) for x, y in poly.exterior.coords[:-1]]
    return f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L{lv}" d="{path(pts, True)}"/>'


# hall
north = [(1172, 1037), (1164, 1037), (1164, 996), (884, 996), (884, 1037), (876, 1037), (876, 1046)]
rim = [(852, 1046), (852, 1037), (844, 1037), (844, 996), (752, 996), (736, 980), (706, 980), (706, 788),
       (736, 788), (752, 772), (844, 772), (844, 730), (884, 730), (884, 772), (1164, 772), (1164, 730),
       (1204, 730), (1204, 772), (1296, 772), (1312, 788), (1342, 788), (1342, 980), (1312, 980), (1296, 996),
       (1204, 996), (1204, 1037), (1196, 1037), (1196, 1046)]
middle = [(1172, 1046)] + north
hall = Polygon(rim + middle)

# west tower, left half; the right half is its mirror, the east tower 320 px on
# the arms are beams nobody crosses: bare paper between their sides (F001)
side = [(852, 1046), (827, 1046), (827, 1162), (812, 1162), (796, 1190), (790, 1200)]
side_u = [(790, 1200), (774, 1228), (797, 1268), (820, 1254)]
south_wall = [(826, 1265), (803, 1278), (826, 1318)]
south_wall = south_wall + [(858, 1318)]
pit_n = [(846, 1180), (828, 1189), (820, 1203), (840, 1215), (846, 1210)]
pit_s = [(814, 1214), (805, 1228), (820, 1254), (826, 1265), (841, 1291), (858, 1291), (858, 1267),
         (849, 1264), (842, 1259), (836, 1252), (833, 1244), (832, 1236), (834, 1225)]
rail = [(846, 1120), (846, 1180)]
arm_n = [(796, 1190), (820, 1203)]
arm_s = [(790, 1200), (814, 1214)]
root = [(840, 1215), (834, 1225)]
foot = [(858, 1291), (858, 1318)]
root_s = [(858, 1267), (870, 1267)]
main = side[:5] + [(820, 1203), (828, 1189), (846, 1180), (846, 1160)]
main = Polygon(main + mir(main)[::-1])
west = side_u + [(805, 1228), (814, 1214)]
sw = [(826, 1265), (803, 1278), (826, 1318), (858, 1318), (858, 1291), (841, 1291)]
top = [(846, 1160), (846, 1210), (840, 1215), (834, 1225), (832, 1236), (833, 1244), (836, 1252), (842, 1259),
       (849, 1264), (858, 1267)]
topf = Polygon(top + mir(top)[::-1])
westf, eastf, swf, sef = (Polygon(q) for q in (west, mir(west), sw, mir(sw)))
for p in (hall, main, westf, swf, topf):
    assert p.is_valid, p


def tower(name, title, dx, n):
    def s(pts):
        return [(x + dx, y) for x, y in pts]
    def sp(p):
        return Polygon(s(p.exterior.coords[:-1]))
    pit, un = ' data-pit="1"', ' data-unreached="1"'
    k = n * 10
    out = [floor(f"floor-{n}", 0, sp(main)), floor(f"floor-{n+1}", 0, sp(swf)), floor(f"floor-{n+2}", 1, sp(topf)),
           floor(f"floor-{k}", 0, sp(westf)), floor(f"floor-{k+1}", 0, sp(eastf)), floor(f"floor-{k+2}", 0, sp(sef))]
    for j, (pts, close, ex) in enumerate([
            (side, 0, ""), (mir(side), 0, ""), (south_wall, 0, un), (rail, 0, ""), (mir(rail), 0, ""),
            (pit_n, 1, pit), (mir(pit_n), 1, pit), (pit_s, 1, pit), (mir(pit_s), 1, pit),
            (side_u, 0, un), (mir(side_u), 0, un), (arm_n, 0, ""), (mir(arm_n), 0, ""), (arm_s, 0, ""),
            (mir(arm_s), 0, ""), (root, 0, ""), (mir(root), 0, ""), (foot, 0, ""), (mir(foot), 0, ""),
            (root_s, 0, ""),
            (mir(south_wall), 0, un), ([(858, 1318), (870, 1318)], 0, "")]):
        out.append(wall(f"wall-{k+j}", path(s(pts), close), ex))
    return f'<g id="{name}" data-name="{title}">\n' + "\n".join(out) + "\n</g>\n"


body = '<g id="hall" data-name="Hall">\n' + "\n".join([
    floor("floor-1", 0, hall), wall("wall-te2c74", path(rim)), wall("wall-1", path(middle))]) + "\n</g>\n"
body += tower("west-tower", "West Tower", 0, 2) + tower("east-tower", "East Tower", 320, 5)
f = sys.argv[1]
t = open(f).read()
head = t[:t.index("</defs>") + 7]
open(f, "w").write(head + "\n" + body + "</svg>\n")
