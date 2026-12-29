s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
i=s.index("def longer("); j=s.index("rot = lambda")
s=s[:i]+'''def bridge(name, a, b, ledges):
    """The way over the gully, from the ledge right to the wall: these two lines are its edges (F001)."""
    ends = [0 if part in ('nw', 'ne', 'se', 'so', 'sw') else 3 for part in name.split('-')]  # 3 px on to the terrace
    s = lambda v: (v > 0) - (v < 0)
    (x0, y0), (x1, y1) = a
    ux, uy = s(x1 - x0), s(y1 - y0)
    x0, y0, x1, y1 = x0 - ux * ends[0], y0 - uy * ends[0], x1 + ux * ends[1], y1 + uy * ends[1]
    ox, oy = s(b[1][0] - a[0][0]) * abs(uy), s(b[1][1] - a[0][1]) * abs(ux)  # towards the wall
    strip = Polygon([(x0 - 6 * ox, y0 - 6 * oy), (x1 - 6 * ox, y1 - 6 * oy), (x1 + 16 * ox, y1 + 16 * oy), (x0 + 16 * ox, y0 + 16 * oy)])
    inside = strip.intersection(Polygon(ext, [HA, HB]))
    mid = Point(sum(p[0] for p in a + b) / 4, sum(p[1] for p in a + b) / 4)
    piece = [p for p in split(inside, MultiLineString(ledges)).geoms] if inside.geom_type == 'Polygon' else \\
            [q for p in inside.geoms for q in split(p, MultiLineString(ledges)).geoms]
    piece = min(piece, key=lambda p: p.distance(mid))
    pts = []
    for x, y in piece.exterior.coords[:-1]:
        p = (round(x), round(y))
        if p not in pts:
            pts.append(p)
    return pts
'''+s[j:]
r("import re","import re\nfrom shapely.geometry import Polygon, Point, MultiLineString\nfrom shapely.ops import split, unary_union")
r("    south = g == 'south-pool'\n","    south = g == 'south-pool'\n    ledges = []\n")
r("        add(g, 'ledge-' + rid,","        ledges.append(pts)\n        add(g, 'ledge-' + rid,")
r("d(longer(a) + longer(b), 1)","d(bridge(name, a, b, ledges), 1)")
s=s.replace("split(inside, MultiLineString(ledges))","cutup(inside, ledges)").replace("split(p, MultiLineString(ledges))","cutup(p, ledges)")
r("def bridge(","""def cutup(poly, ledges):
    from shapely.ops import polygonize
    from shapely.geometry import GeometryCollection
    net = unary_union([poly.boundary, MultiLineString(ledges)])
    return GeometryCollection([q for q in polygonize(net) if poly.buffer(0.01).contains(q.representative_point())])
def bridge(""")
s=s.replace("import split, unary_union","import unary_union")
open('scratch/build.py','w').write(s)
