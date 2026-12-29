s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("        add(g, new('floor'), 'floor-L1', 'rm-f-floor_built', d(bridge(name, a, b, ledges), 1))",
"""        piece = bridge(name, a, b, ledges)
        add(g, new('floor'), 'floor-L1', 'rm-f-floor_built', d(piece, 1))
        # the two sides of the gully run on under it, from the ledge to the wall (F003)
        sg = lambda v: (v > 0) - (v < 0)
        ox, oy = (0, sg(b[0][1] - a[0][1])) if a[0][1] == a[1][1] else (sg(b[0][0] - a[0][0]), 0)
        for x, y in a:
            cut = LineString([(x, y), (x + 20 * ox, y + 20 * oy)]).intersection(Polygon(piece).buffer(0.01))
            cut = max(getattr(cut, 'geoms', [cut]), key=lambda c: c.length)
            add(g, new('wall'), 'walls-hidden', 'rm-s-wall', d([(round(u), round(v)) for u, v in (cut.coords[0], cut.coords[-1])]))""")
r("Polygon, Point,","LineString, Polygon, Point,")
r("'context', 'rm-f-floor_field', d(P(s), 1))","'context', 'rm-f-floor_field', d(P(s), 1), ' data-covered=\"yes\"')")
open('scratch/build.py','w').write(s)
