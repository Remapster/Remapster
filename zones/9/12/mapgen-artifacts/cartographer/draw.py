"""Writes out/drawing.svg: the west half is given, the east half is its mirror image (x -> 2048 - x)."""
import re

W = "rm-s-wall_built"
F = "rm-f-floor_built"


def mirror(d):
    d = re.sub(r"(-?\d+),(-?\d+)", lambda m: f"{2048 - int(m[1])},{m[2]}", d)
    return d


def el(i, layer, d):
    if not i.startswith("wall-t"):
        k = "wall" if layer == "walls" else "floor"
        N[k] += 1
        i = f"{k}-{N[k]}"
    return f'<path id="{i}" class="{F if "floor" in layer or layer == "context" else W}" data-layer="{layer}" d="{d}"/>'


RING = "952,915 L945,911 L941,904 L939,896 L941,888 L945,881 L952,877 L960,875 L968,877 L975,881 L979,888 L981,896 L979,904 L975,911 L968,915"
EDGE = "L968,938 L976,936 L982,931 L988,929 L993,930 L997,933 L1000,937"
HOLE = "L950,906 L947,901 L946,896 L947,891 L950,886 L955,883 L960,882 L965,883 L970,886 L973,891 L974,896 L973,901 L970,906 L968,907"
# round wall, radius 57 round (960,896), every 15 degrees or so, from the passage's east side round to its west side
import math
pts = []
for k in range(25):
    t = math.radians(45.7 - 335.2 * k / 24)
    pts.append((round(960 + 57 * math.cos(t)), round(896 + 57 * math.sin(t))))
CIRCLE = "M1000,937 " + " ".join(f"L{x},{y}" for x, y in pts[1:-1]) + " L979,950 L979,965"

lift_floor = f"M{RING} {EDGE} L1004,947 L1005,965 L979,965 L979,950 L966,953 L952,952 Z"
areas = []
N = {"floor": 0, "wall": 0}


def area(i, name, items):
    areas.append(f'<g id="{i}" data-name="{name}">\n' + "\n".join(items) + "\n</g>")


for side, m, ids in (("west", lambda d: d, ("wall-t286a6", "wall-t18d87", "wall-te8bcb")),
                     ("east", mirror, ("wall-t0311e", "wall-t68ae8", "wall-tbb8f5"))):
    area(f"lift-room-{side}", f"{side.title()} Lift Room", [
        el(f"floor-lift-{side}", "floor-L0", m(lift_floor)),
        el(f"wall-lift-{side}", "walls", m(CIRCLE)),
        el(ids[0], "walls", m(f"M952,952 L{RING} {EDGE}")),
        el(ids[1], "walls", m(f"M952,907 {HOLE}")),
        el(ids[2], "walls", m("M1000,937 L1004,947 L1005,965")),
    ])

for side, m, ids in (("west", lambda d: d, ("wall-t91d64", "wall-t497a4", "wall-t3ddb2", "wall-t0e323")),
                     ("east", mirror, ("wall-t53243", "wall-t53243.1", "wall-t85100", "wall-t04980"))):
    area(f"room-{side}", f"{side.title()} Room", [
        el(f"floor-room-{side}", "floor-L0", m("M966,965 L1018,965 L1018,1019 L966,1019 Z")),
        el(ids[0], "walls", m("M987,965 L966,965 L966,987 M966,997 L966,1019 L987,1019")),
        el(ids[1], "walls", m("M997,965 L1018,965 L1018,1019 L997,1019")),
    ])
    area(f"stairs-{side}", f"{side.title()} Stairs", [
        el(f"floor-stairs-{side}", "floor-L0", m("M832,979 L966,979 L966,1005 L832,1005 Z")),
        el(f"context-stairs-{side}", "context", m("M804,979 L832,979 L832,1005 L804,1005 Z")),
        el(ids[2], "walls", m("M832,979 L966,979")),
        el(ids[3], "walls", m("M832,1005 L966,1005")),
    ])

area("great-hall", "Great Hall", [
    el("floor-hall", "floor-L0",
       "M967,1030 L979,1030 L979,1019 L1005,1019 L1005,1030 L1043,1030 L1043,1019 L1069,1019 L1069,1030 L1081,1030 "
       "L1081,1043 L1094,1043 L1094,1069 L1081,1069 L1081,1082 L967,1082 L967,1069 L954,1069 L954,1043 L967,1043 Z"),
    el("wall-ta2d27", "walls", "M1005,1019 L1005,1030 L1043,1030 L1043,1019"),
    el("wall-t08a05", "walls", "M954,1043 L967,1043 L967,1030 L979,1030 L979,1019"),
    el("wall-t162f6", "walls", "M1094,1043 L1081,1043 L1081,1030 L1069,1030 L1069,1019"),
    el("wall-tfa90d", "walls", "M954,1069 L967,1069 L967,1082 L987,1082"),
    el("wall-t71ffb", "walls", "M1094,1069 L1081,1069 L1081,1082 L997,1082"),
])
for side, m, ids in (("west", lambda d: d, ("wall-t6a371", "wall-t36131")),
                     ("east", mirror, ("wall-t8c1e3", "wall-t3bf97"))):
    area(f"side-room-{side}", f"{side.title()} Side Room", [
        el(f"floor-side-{side}", "floor-L0",
           m("M902,1030 L954,1030 L954,1082 L902,1082 Z M924,1052 L924,1060 L932,1060 L932,1052 Z")),
        el(ids[0], "walls", m("M954,1043 L954,1030 L902,1030 L902,1082 L954,1082 L954,1069")),
        el(ids[1], "walls", m("M924,1052 L932,1052 L932,1060 L924,1060 Z")),
    ])
area("entrance-corridor", "Entrance Corridor", [
    el("floor-corridor", "floor-L0",
       "M979,1082 L1005,1082 L1005,1107 L1101,1107 L1101,1360 L1075,1360 L1075,1133 L979,1133 Z"),
    el("context-corridor", "context", "M1075,1360 L1101,1360 L1101,1421 L1075,1421 Z"),
    el("wall-t94e1b", "walls", "M979,1082 L979,1133 L1075,1133 L1075,1360"),
    el("wall-t1872d", "walls", "M1005,1082 L1005,1107 L1101,1107 L1101,1360"),
])

p = "out/drawing.svg"
head = open(p).read().split("</defs>")[0] + "</defs>\n"
open(p, "w").write(head + "\n".join(areas) + "\n</svg>\n")
