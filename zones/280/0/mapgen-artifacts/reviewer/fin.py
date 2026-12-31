import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right and easy to read: one floor runs from the garden and its beach through the open rock to the cove, closed everywhere else, and every line stands where the data has it. Two blemishes are left: a corner of sand cut off at the cove, and an ore boulder that does not read as a boulder. Whether players get onto the grove, and whether the cove leads on, only the editors can say."
d['coverage']['I-6']+=" It is hard to tell from a niche of the rock (raised, low)."
d['new']=[
{"role":"cartographer","cell":"D-8/b1","box":[474,948,510,992],"ids":["wall-1","floor-3"],"severity":"low","category":"correctness",
 "title":"wall-1 cuts off a corner of the cove's sand",
 "text":"The texture and height maps (trim passage) show the cove's sand going on north of wall-1, in a triangle from about 481,949 to 481,981 and 508,974, at the same height as the sand beside it and with no drop between. It is about 3.5 yalms wide and 3 deep, more than the nooks W-07 lets go. Right would be wall-1 and the edge of floor-3 running round it, along the end of the sand, still closed (E-01)."},
{"role":"decorator","cell":"I-6/a1","box":[1056,694,1102,728],"ids":["ore-boulder"],"severity":"low","category":"readability",
 "title":"The ore boulder reads as a niche in the rock",
 "text":"ore-boulder is an empty outline in the walls' ink and nearly their width, with the same bare paper inside as the land behind it. Where it takes the place of ledge-te31d4 the eye takes it for a small walled pocket. In 3D it is one dark round boulder in front of the rock face. Its place and size are right. A few plain inner lines for its facets, or the rm-rock stencil at that spot, would show what it is; the rock face's line must stay joined on both sides. Also in: H-5, H-6."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Mog Garden (280/0)

The map is right and readable. Two low findings, none that sends it back.

## Routes

The data has no exits, so the walk starts on the largest floor, the garden.

- Garden to the beach: H-6, H-7, G-7, H-8. Open all the way; furrows, platform and palms leave room. Nothing raised.
- Garden round the pond to the boulder: G-6, H-5, H-6, I-6. The pond is closed and reads as water. Raised: the ore boulder reads as a niche (low).
- Garden to the grove in the north: H-5, G-5. The picture says closed, and the 3D view shows an unbroken rock face of about 2.5 yalms. No finding; see below.
- Beach west through the rock to the cove: G-8, F-8, E-8, D-8. Reads as one open way. Rock leans over it, but the 3D view shows sky from end to end, so solid sides are right.
- Cove to its ends: D-8. Closed by shore and rock. Raised: a corner of sand is left out in the north-west (low).
- Beach to its east end: H-8, I-8, I-9. Shore, wall and headland meet; an unseen wall runs along the water's edge.

There is no game map, so no landmark could be compared with one.

## Checks

- reach: one island, meant, as the data has no exits.
- lint: five loose ends. Four run off the map; at 1316,1088 the pale coast takes over.
- doors: the boxes flagged are furrows, small things and the boulder, not doorways. _7sj opens and shuts and is drawn open (E-01). _7sa is the question below.
- drops: only crops and slopes on land nobody reaches.
- decor-check: the boulder covers the ledge on purpose, as in 3D.

## Unsure

- Grove: reachable.geojson says people get there on foot, but no picture shows how. The box _7sa (6 by 3 yalms) stands along the rock face at 1041,688 and may be a way up. If it is, the grove needs floor and an opening. For the editors.
- Cove: does the way lead on to the zone's second map (280/101)? If so, its end has to open. For the editors.
- The coast between the garden's rock and the forest scenery (x 440 to 460 and 1314 to 1372) is a guess, as there is no data.
- The two rocks in the sea are pale outlines without fill. Their tops lie about at the water's height, so I let that stand.
- No names: nothing in the data gives any, so the editors would have to supply them.
""")
