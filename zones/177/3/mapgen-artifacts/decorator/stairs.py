"""Treads of the west ramp, wall to wall, fanned at the two bends. Prints the XML."""
import math
from shapely.geometry import LineString

OUT = LineString([(844, 1170), (812, 1173), (790, 1175), (771, 1170), (747, 1142), (745, 1122), (748, 1085),
                  (746, 1046), (750, 1027), (780, 1002), (816, 1004), (836, 1009), (850, 1009)])
INN = LineString([(850, 1039), (836, 1039), (816, 1043), (795, 1048), (788, 1070), (788, 1104), (793, 1127),
                  (812, 1133), (844, 1133)])
rays = []
A, B = (804, 1060), (804, 1116)          # turning points of the two bends, just inside the inner wall
for x in (829, 824, 819, 814, 809):
    rays.append(((x, 1060), (0, -1)))
N = 11
for i in range(N + 1):                   # north to west
    a = math.radians(90 * i / N)
    rays.append((A, (-math.sin(a), -math.cos(a))))
for y in (1065, 1070, 1075, 1080, 1085, 1091, 1096, 1101, 1106, 1111):
    rays.append(((804, y), (-1, 0)))
for i in range(N + 1):                   # west to south
    a = math.radians(90 * i / N)
    rays.append((B, (-math.cos(a), math.sin(a))))
for x in (809, 814, 819, 824, 829):
    rays.append(((x, 1116), (0, 1)))

for n, ((x, y), (dx, dy)) in enumerate(rays, 1):
    ray = LineString([(x, y), (x + 120 * dx, y + 120 * dy)])
    def hit(w):
        g = ray.intersection(w)
        pts = [g] if g.geom_type == "Point" else [p for p in getattr(g, "geoms", [])]
        return min(pts, key=lambda p: math.hypot(p.x - x, p.y - y))
    p, q = hit(INN), hit(OUT)
    print(f'<path id="stair-ramp-{n}" data-layer="stairs" class="rm-s-stair" '
          f'd="M{round(p.x)},{round(p.y)} L{round(q.x)},{round(q.y)}"/>')
