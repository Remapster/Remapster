# Writes out/drawing.svg: the west hall from circles and straight lines, the east hall as its mirror (x -> 2048 - x).
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
B = "rm-s-wall_built"

# A run is a start point, then ("L", x, y) or ("A", r, large, sweep, x, y).
NORTH = [(742, 979), ("L", 748, 968), ("L", 780, 968), ("A", 57, 0, 1, 818, 937),
         ("L", 818, 848), ("L", 848, 818), ("L", 904, 818), ("A", 58, 0, 1, 919, 791), ("A", 58, 0, 1, 960, 774), ("A", 58, 0, 1, 1001, 791), ("A", 58, 0, 1, 1018, 832), ("A", 58, 0, 1, 1001, 873), ("A", 58, 0, 1, 960, 890), ("A", 58, 0, 1, 919, 873), ("A", 58, 0, 1, 904, 846),
         ("L", 862, 846), ("L", 846, 862), ("L", 846, 937), ("A", 57, 0, 1, 884, 968),
         ("L", 916, 968), ("L", 922, 979)]
EAST = [(940, 997), ("L", 952, 1004), ("L", 952, 1036), ("A", 57, 0, 1, 985, 1088), ("A", 57, 0, 1, 952, 1140),
        ("L", 952, 1172), ("L", 940, 1179)]
SOUTH = [(922, 1197), ("L", 916, 1208), ("L", 884, 1208), ("A", 57, 0, 1, 846, 1239),
         ("L", 846, 1288), ("A", 58, 0, 1, 873, 1303), ("A", 58, 0, 1, 890, 1344), ("A", 58, 0, 1, 873, 1385), ("A", 58, 0, 1, 832, 1402), ("A", 58, 0, 1, 791, 1385), ("A", 58, 0, 1, 774, 1344), ("A", 58, 0, 1, 791, 1303), ("A", 58, 0, 1, 818, 1288), ("L", 818, 1239),
         ("A", 57, 0, 1, 780, 1208), ("L", 748, 1208), ("L", 742, 1197)]
WEST = [(724, 1179), ("L", 712, 1172), ("L", 712, 1140), ("A", 57, 0, 1, 679, 1088), ("A", 57, 0, 1, 712, 1036),
        ("L", 712, 1004), ("L", 724, 997)]
# the hall-side end of each basin, as the hall's floor goes round it (the basin bulges into the hall)
RIM = {"ne": ("A", 13, 0, 0, 940, 997), "se": ("A", 13, 0, 0, 922, 1197),
       "sw": ("A", 13, 0, 0, 724, 1179), "nw": ("A", 13, 0, 0, 742, 979)}
BASIN = [(716, 959), ("L", 732, 974), ("A", 13, 1, 1, 719, 987), ("L", 704, 971), ("A", 18, 1, 1, 716, 959)]
PLATFORM = [(936, 824), ("L", 946, 824), ("A", 16, 1, 1, 946, 840), ("L", 936, 840)]


def flip(run, fx=None, fy=None):
    """Mirror a run: x -> fx - x, y -> fy - y; one mirror turns the arcs round."""
    mx = (lambda x: fx - x) if fx is not None else (lambda x: x)
    my = (lambda y: fy - y) if fy is not None else (lambda y: y)
    odd = (fx is not None) != (fy is not None)
    out = []
    for s in run:
        if s[0] == "L":
            out.append(("L", mx(s[1]), my(s[2])))
        elif s[0] == "A":
            out.append(("A", s[1], s[2], 1 - s[3] if odd else s[3], mx(s[4]), my(s[5])))
        else:
            out.append((mx(s[0]), my(s[1])))
    return out


def curve(p, s):
    """A short arc of a big circle as one cubic: compose cuts each curve in 8, so short curves stay smooth."""
    (x0, y0), (_, r, _, sweep, x1, y1) = p, s
    dx, dy = x1 - x0, y1 - y0
    half = math.hypot(dx, dy) / 2
    h = math.sqrt(r * r - half * half) / (2 * half) * (1 if sweep else -1)
    cx, cy = (x0 + x1) / 2 - dy * h, (y0 + y1) / 2 + dx * h
    k = 4 / 3 * math.tan(math.asin(half / r) / 2) * (1 if sweep else -1)
    c = (x0 - (y0 - cy) * k, y0 + (x0 - cx) * k, x1 + (y1 - cy) * k, y1 - (x1 - cx) * k)
    a, b, e, f = (round(v) for v in c)
    return f"C{a},{b} {e},{f} {x1},{y1}"


def d(run, close=False):
    out, at = [f"M{run[0][0]},{run[0][1]}"], run[0]
    for s in run[1:]:
        if s[0] == "L":
            out.append(f"L{s[1]},{s[2]}")
        elif s[1] > 50:
            out.append(curve(at, s))
        else:
            out.append(f"A{s[1]},{s[1]} 0 {s[2]} {s[3]} {s[4]},{s[5]}")
        at = s[-2:]
    return " ".join(out) + (" Z" if close else "")


FLOOR = NORTH + [RIM["ne"]] + EAST[1:] + [RIM["se"]] + SOUTH[1:] + [RIM["sw"]] + WEST[1:] + [RIM["nw"]]


def hall(name, title, fx, ids, n):
    m = lambda run: flip(run, fx=fx)
    el = [f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L0" d="{d(m(FLOOR), True)}"/>']
    wall = lambda i, run, close=False: el.append(
        f'<path id="{i}" class="{B}" data-layer="walls" d="{d(m(run), close)}"/>')
    for key, run in (("north", NORTH), ("east", EAST), ("south", SOUTH), ("west", WEST)):
        wall(ids[key], run)
    for key, a in (("nw", {}), ("ne", {"fx": 1664}), ("sw", {"fy": 2176}), ("se", {"fx": 1664, "fy": 2176})):
        wall(ids[key], flip(BASIN, **a), True)
    wall(ids["platform"], PLATFORM)
    return f'<g id="{name}" data-name="{title}">\n' + "\n".join(el) + "\n</g>\n"


west = dict(north="wall-t5cff7", east="wall-tfccc4", south="wall-t18ef9", west="wall-1",
            nw="wall-2", ne="wall-t8a9b9", sw="wall-t3a5c7", se="wall-t85c12", platform="ledge-1")
# mirrored: the run called east lies in the west of the east hall
east = dict(north="wall-t06d8c", east="wall-3", south="wall-tc28bf", west="wall-t7bc56",
            nw="wall-tffa1f", ne="wall-4", sw="wall-t38719", se="wall-te9f47", platform="ledge-2")
src = (ROOT / "drawing.svg").read_text()
body = hall("west-hall", "West hall", None, west, 1) + hall("east-hall", "East hall", 2048, east, 2)
(ROOT / "out/drawing.svg").write_text(src.replace("</svg>", body + "</svg>"))
