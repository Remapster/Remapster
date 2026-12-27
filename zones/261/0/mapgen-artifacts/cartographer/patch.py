import re
s = open('scratch/draw.py').read()
s = s.replace("""open_at = shapely""", """# the three bays by hand: wall, shore at about -4 yalm, wall; the coast starts at the same corners
BAYS = [
    (box(1336, 943, 1375, 1007), [(1338, 947), (1353, 949), (1351, 960), (1350, 980), (1352, 1002), (1336, 1004)]),
    (box(1305, 1072, 1345, 1140), [(1307, 1076), (1322, 1077), (1319, 1088), (1318, 1110), (1321, 1131), (1305, 1132)]),
    (box(1305, 1198, 1345, 1270), [(1305, 1204), (1322, 1205), (1318, 1215), (1318, 1240), (1321, 1259), (1305, 1260)]),
]
COAST = [
    [(1539, 897), (1530, 897), (1527, 909), (1518, 910), (1512, 916), (1445, 917), (1438, 921), (1433, 929), (1431, 941),
     (1422, 942), (1416, 948), (1363, 948), (1353, 949)],
    [(1352, 1002), (1362, 1004), (1421, 1004), (1426, 1014), (1432, 1021), (1432, 1067), (1422, 1070), (1416, 1076),
     (1331, 1076), (1322, 1077)],
    [(1321, 1131), (1331, 1133), (1392, 1132), (1394, 1142), (1400, 1148), (1399, 1197), (1390, 1198), (1384, 1204),
     (1331, 1204), (1322, 1205)],
    [(1321, 1259), (1331, 1261), (1360, 1260), (1362, 1270), (1368, 1277), (1370, 1289), (1376, 1292), (1392, 1292),
     (1394, 1302), (1400, 1308), (1402, 1313)],
]


def replace_run(pts, b, new):
    inside = [b.covers(shapely.Point(p)) for p in pts]
    i = next(k for k in range(len(pts)) if inside[k] and not inside[k - 1])
    pts, inside = pts[i:] + pts[:i], inside[i:] + inside[:i]
    j = inside.index(False)
    print('bay', b.bounds, 'old', pts[-1], pts[:j], pts[j], 'left inside', sum(inside[j:]))
    if shapely.Point(pts[-1]).distance(shapely.Point(new[0])) > shapely.Point(pts[j]).distance(shapely.Point(new[0])):
        new = new[::-1]
    return new + pts[j:]


ext = list(main.exterior.coords)[:-1]
for b, new in BAYS:
    ext = replace_run(ext, b, new)
main = Polygon(ext, [h.coords for h in main.interiors])
assert main.is_valid

open_at = shapely""")
a, b = s.index("# the coast: the -4"), s.index("svg = open(")
s = s[:a] + "coast = [LineString(c) for c in COAST]\n\n" + s[b:]
s = s.replace("d_poly(p))\n    o.append('</g>')", "d_poly(p), ' data-covered=\"no\"')\n    o.append('</g>')")
open('scratch/draw.py', 'w').write(s)
