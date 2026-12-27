p='scratch/build.py'
s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("g=g.union(W.intersection(box(418,1316,446,1333)))","g=g.intersection(box(0,0,2048,1329)).union(box(422,1318,449,1330))")
r("Each island's line is the edge of the walkable floor, so the rocky slope outside it, up to about 10 px wide, is left out.","Each island's line is the edge of the turf people walk on, so the rocky slope outside it, up to about 10 px wide, is left out. The small notches in the rims are cracks 5 to 10 yalm deep with a loose rock in them; walkable.geojson covers them, the game map draws them as notches too.")
r("Drops that svgq finish reports beside the floor are rocks and notches at the rim.","Most drops that svgq finish still reports on the islands lie within 5 px of the rim; the sampled ones farther in are uneven slopes of 1 to 3 yalm.")
r('{"id":"zone-markers"','{"id":"stone-platform","for":["decorator","reviewer"],"text":"The geomagnetic fount stands at the south edge of a small paved platform, about 27 by 10 px. It is drawn as part of the natural floor, being so small, and its south edge is set 2 px out so that the marker lies on floor.","applies_to":{"box":[418,1314,452,1334]}},\n{"id":"zone-markers"')
r("The rim is the edge of the walkable floor, smoothed, and checked","The rim is the edge of the connected turf within the walkable floor, smoothed, and checked")
r("- **Central land**: coast","- **Notches**: the cracks round loose rocks at the rims are cut out of the floor, as on the game map, although walkable.geojson covers them.\n- **Central land**: coast")
r("- What the two zone markers","- Whether the loose rocks in the notches can be stood on; they are left out of the floor.\n- What the two zone markers")
open(p,'w').write(s)
