import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["I-9"]="south passage of the lower tunnel open, solid sides, fades; clean"
d["summary"]="The four pits are as W-11, W-12 and ticket #350 want them: one closed line each, the cave wall included, filled right up to the line, with no other fill, edge or red arrow. They carry data-pit instead of the ticket's data-hole, and that is right: nobody can walk on from their bottoms. All ways are open; two blemishes remain, one passage drawn unlike the other three and the colour of the pools."
d["new"]=[
{"role":"cartographer","cell":"F-10/b1","box":[750,1216,788,1256],"ids":["floor-3"],"severity":"low","category":"design",
"title":"South-west passage has dashed sides, the other three solid ones",
"text":"The sides of the way past the passage at (768,1216) are dashed, while those of floor-4, floor-5 and floor-6 are solid. All four are the same cave tunnel going on into another map, and the game map draws this one openly, with solid sides, like the others. Dashes say that something covers the way (E-02, L-05). compose chose them by itself (data-covered=\"yes\" in map.svg). Right: solid sides that fade out, as at the other three: set data-covered=\"no\" on floor-3 in the drawing."},
{"role":"decorator","cell":"G-7/d4","box":[660,718,1456,1130],"ids":["pool-w1","pool-w2","pool-w3","pool-w4","pool-w5","pool-w6","pool-w7","pool-m1","pool-m2","pool-m3","pool-n1","pool-n2","pool-n3"],"severity":"low","category":"design",
"title":"The cave pools have the river colour, not the pond colour",
"text":"The thirteen small standing pools in the three chambers use rm-f-water, the colour of sea, lakes and rivers. S-03 gives ponds and springs the greener rm-f-pond, and these are shallow pools a few yalms wide with no stream. Right: class rm-f-pond on these thirteen shapes; their outlines and edges stay as they are. Also in: E-8, F-8, E-9, F-9, G-8, G-9, K-6."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review 0, map 173/3 (ticket #350)

The pits are done as asked. Two low findings: the dashed sides of the south-west passage, and the colour of the pools.

What I am unsure of:

- data-pit or data-hole: the ticket asks for data-hole, the cartographer set data-pit. I agree with the cartographer. In 3D, with the whole zone shown, each pit has only a short stub under the rock that ends in black, and no walked floor. W-12 names pits of this zone as its example. If the editors know a way on from the bottom, the mark must be data-hole.
- The data flags the pit bottoms as water at -0.7. The texture shows dark rock and the game map no water, so I raised nothing.
- The pools: S-03 does not say whether a pool in a cave is a pond. I read it so; earlier reviews let the river colour pass.
- The game map draws one of the thirteen pools only; the others are from the texture and the water data.
- The thinner rock column, wall-16 at (1318,1043): the walkable data runs over it, the texture and heights show it.

Looked at and found fine: the free ends of ledge-5 and ledge-6, door _4t1 (a free-standing clam), and the drops with no line, which I take from the last review as coral, sloping rock and burrow mouths.
""")
