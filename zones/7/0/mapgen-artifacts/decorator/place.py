"""Hills at the game map's peaks, each moved the least that clears lines, floor, pits, labels and arrows."""
import re, math, random
from shapely.geometry import Polygon, LineString, box, Point
from shapely import affinity
from shapely.ops import unary_union

random.seed(7)
src = open('drawing.svg').read()
lines, areas = [], []
for tag in re.findall(r'<path [^>]*>', src):
    d = re.search(r' d="([^"]*)"', tag).group(1)
    for sub in re.split(r'(?=M)', d):
        p = [tuple(map(float, a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)', sub)]
        if len(p) < 2:
            continue
        if 'data-layer="walls"' in tag:
            lines.append(LineString(p + ([p[0]] if 'Z' in sub else [])))
        if ('floor-' in tag or 'context' in tag or 'data-pit' in tag) and len(p) > 2:
            areas.append(Polygon(p).buffer(0))
keep = [box(955, 738, 1262, 802),                       # Boneyard Gully
        LineString([(940, 846), (985, 801)]).buffer(17), LineString([(1008, 854), (1008, 800)]).buffer(12),
        LineString([(1071, 950), (1071, 1026)]).buffer(11)]     # the one-way arrow
blocked = unary_union([l.buffer(4.5) for l in lines] + [a.buffer(2) for a in areas] + keep)
# the hill as drawn, about its anchor (18, 32)
HILL = Polygon([(17.4, 2.5), (20, 7), (25, 18), (33.3, 29), (18, 32.5), (2.7, 32.3), (10, 15.5), (14.5, 6)])
HILL = affinity.translate(HILL, -18, -32)

# foot of each peak on the game map, px; the third number is its size there
PEAKS = [(876, 748, 1.1), (894, 766, 1.0), (808, 808, 1.1), (878, 804, .95), (914, 815, 1.1), (934, 816, 1.0),
 (802, 865, 1.1), (822, 886, 1.0), (896, 876, 1.1), (922, 876, 1.0), (956, 890, 1.1), (985, 896, 1.0),
 (1018, 905, 1.1), (1055, 920, 1.1), (1080, 912, .95), (1116, 928, 1.1), (1162, 912, 1.1), (1184, 930, 1.0),
 (1208, 880, 1.1), (1230, 890, 1.0), (1208, 936, 1.0), (798, 925, 1.05), (824, 942, 1.0), (902, 930, 1.0),
 (936, 942, .95), (944, 965, .95), (1000, 938, 1.0), (984, 984, 1.05), (1028, 972, 1.05), (1044, 986, 1.0),
 (1106, 990, 1.0), (1130, 992, .95), (1142, 956, 1.0), (1164, 972, 1.05), (1076, 1012, .95),
 (842, 984, 1.0), (862, 990, .95), (786, 1002, 1.0), (814, 1000, .95), (838, 1008, 1.1), (830, 1056, 1.0),
 (862, 1056, 1.1), (898, 1050, 1.1), (960, 1052, 1.1), (992, 1044, 1.0), (1016, 1036, .95), (1004, 1066, .95),
 (926, 1100, 1.1), (946, 1126, 1.0), (980, 1114, 1.0), (906, 1176, 1.05), (950, 1160, 1.05), (924, 1192, 1.0),
 (986, 1194, 1.0), (896, 1220, 1.1), (924, 1222, 1.0), (954, 1222, 1.05), (1062, 1110, 1.1), (1080, 1090, 1.0),
 (1100, 1112, 1.05), (1086, 1042, .95), (1044, 1160, 1.05), (1114, 1164, 1.1), (1050, 1196, 1.0), (1030, 1218, .9)]
REACH, placed, dropped = 44, [], []
for x, y, s in PEAKS:
    best = None
    for k in [s] + [v for v in (1.0, .95, .9) if v < s]:
        g0 = affinity.scale(HILL, k, k, origin=(0, 0))
        for dx in range(-REACH, REACH + 1, 2):
            for dy in range(-REACH, REACH + 1, 2):
                r = math.hypot(dx, dy)
                if r > REACH or (best and r + (s - k) * 40 >= best[0]):
                    continue
                g = affinity.translate(g0, x + dx, y + dy)
                if g.intersects(blocked) or any(g.intersection(p[3]).area > .04 * g.area for p in placed):
                    continue
                best = (r + (s - k) * 40, x + dx, y + dy, k, g)
    if best:
        placed.append((best[1], best[2], best[3], best[4]))
    else:
        dropped.append((x, y))
print(len(placed), 'placed; left out', dropped)
GROUP = 'tunnels'
out = []
for i, (x, y, k, _) in enumerate(sorted(placed, key=lambda p: (p[1], p[0])), 1):
    m = f' transform="translate({2*x} 0) scale(-1 1)"' if random.random() < .4 else ''
    out.append(f'<use id="hill-{i}" data-layer="decorations" href="#rm-hill" x="{x-18*k:.1f}" y="{y-32*k:.1f}" '
               f'width="{36*k:.1f}" height="{34*k:.1f}"{m}/>')
out.append('<use id="drop-z074" data-layer="decorations" href="#rm-one-way" x="1042.9" y="968.4" width="72.8" height="26" '
           'transform="rotate(90 1071.5 982)"/>')
f = open('out/decor.svg').read()
f = re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)' % GROUP, lambda m: m[1] + '\n'.join(out) + '\n' + m[2], f, flags=re.S)
open('out/decor.svg', 'w').write(f)
# the clearest spot on top of Parradamo Tor for the leader's dot
top = box(1290, 1045, 1362, 1160)
al = unary_union(lines)
print('tor dot', max(((round(al.distance(Point(a, b)), 1), a, b) for a in range(1270, 1362) for b in range(1050, 1160))))
