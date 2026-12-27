import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: halls straight and joined, all five doorways open, tunnels true to the data, hole and covered tunnel drawn as the style guide asks, every exit open and named. One drop across the north tunnel has no line. Two small blemishes are for compose."
d['coverage']['F-4']="Walls whole and on the data; the rock sill across the tunnel near 757,501 has no ledge; a faint tone band on the exit line y 451"
d['coverage']['H-4']="Tunnel walls whole and on the data; a faint upright tone band on the exit line x 1067"
d['new']=[
{"role":"cartographer","cell":"F-4/b2","box":[738,494,774,510],"ids":["floor-1","wall-t38adc","wall-t22e02"],"severity":"medium","category":"missing",
 "title":"The rock sill across the north tunnel has no ledge",
 "text":"Just south of exit z5su a rock sill crosses the tunnel from wall to wall. In the height map (caves) the ground falls southward from about -17.0 at y 499 to -18.7 to -19.1 at y 503: 1.7 to 2.1 yalm down within about 1 yalm, more than the 1 yalm people can walk up. In 3D, seen from 756,515 to the north, it is a rock face about as high as the eye. The walkable floor runs over it, but it also runs over the big boulder beside it, so it does not show that people can climb here. W-05 asks for a line. Right: one natural ledge along the top edge of the sill, about y 500, that ends on wall-t38adc in the west and on wall-t22e02 in the east, the floor going on below it on both sides. The decorator's handoff sill-in-north-tunnel describes the same spot. Once the ledge is there, the decorator adds one red arrow across it, from north to south (E-09). If you find proof that people can walk up, say so and leave the line out."},
{"role":"compose","cell":"E-7/a2","box":[574,881,606,940],"ids":["wall-t0edea","wall-t1189a"],"severity":"low","category":"design",
 "title":"The west hall's two walls end cut off square",
 "text":"At x 576 the west hall ends open at the data's edge, which is right, but both of its walls stop with full width and a square end. W-10 asks for a line that ends in the open to taper to a point over its last 28 px. The game map lets them run thin there too. Also in: D-7, where the last 2 px lie."},
{"role":"compose","cell":"H-4/d3","box":[1064,493,1068,531],"ids":["floor-1","floor-4"],"severity":"low","category":"design",
 "title":"A faint band of darker tone lies across the tunnels at the exit lines",
 "text":"Where the map's floor meets the way past an exit, a band about 1.5 px wide and slightly darker runs from wall to wall. Here it is at x 1066. E-02 asks for a floor that goes on without a seam. It shows only close up. Also in: F-4 at y 451 (floor-1 and floor-3), D-4 at y 570 (floor-1 and floor-2)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 208/4, Quicksand Caves

All 38 cells looked at. Three findings: one medium for the cartographer, two low for compose.

## Unsure of

- **The sill in the north tunnel (F-4).** The height map and 3D show a rock face of 1.7 to 2.1 yalm. The walkable floor runs across it, but also over a boulder beside it, so I do not take it as proof. Somebody who can walk there in the game could settle it: can people get back up to the exit?
- **The four floor plates (disc-1 to disc-4).** The one I measured is about 0.2 yalm high, and the game map does not draw them. I left them: they are thin, clear of the walls, and L-03 allows decorations. The editors may prefer the plain floor of the game map.
- **The hole in the west hall.** I followed the surveyor: a way down only. The data does not say so.

## Looked at and fine

- lint's two loose ends (576,883 and 576,938) are the open west end of the hall. Only the shape of the ends is a finding.
- reach's two islands are meant: the tunnel under the hall, and the hall west of the hole. The reasons hold.
- drops: apart from the sill, those listed lie past the drawn ways or are rocks and banks at the tunnel walls.
- doors, labels, leaders and decor-check are clean.
- The south-east corridor climbs 16 yalm and keeps nearly the same tone. With the heights in use one step of tone is 15 yalm, so this follows the rule.
""")
