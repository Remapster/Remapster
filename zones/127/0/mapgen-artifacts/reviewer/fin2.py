import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clean. All four crystals are now chains of links, as Akaden's two remarks ask; in the two halls they lie on a wall line of their own, and every wall ends on it with no gap. The sides past the Qufim Island exit are solid, both wishes of the ticket are still in the map, and every way is open. No new findings."
d['remarks']={}
d['new']=[]
d['changes']=[
{"id":"F006","status":"fixed","why":"both sides of floor-5 are solid past the exit and fade out at about x 1638; wall-12 to wall-15 are still dashed, as they should be"},
{"id":"F007","status":"fixed","why":"the four smooth shapes are gone and each ridge is a chain of links: in the halls on wall-17 and wall-18, in the north pale and over the joins of wall-5 to wall-9 with no gap. It is no duplicate of F004, which was about the fills of the four boulders. The north-west chain keeps the remark's ends, which is right"},
{"id":"F008","status":"fixed","why":"wall-17 and wall-18 close the halls on the middle line of the crystals; wall-1, wall-2, wall-3, wall-t12180, wall-tee0e1 and the boulder ledge-t0d5c0 end on them, and at zoom 8 to 12 no gap and no bare floor edge shows. The other names than in the remark are fine, as the drawing takes only a kind and a number"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r2, map 127/0 (Behemoth's Dominion)

No new findings, and none is open. F006 (dashed sides past the exit), F007 (crystals as smooth shapes) and F008 (no wall under the crystals) are fixed; F004 and F005, the ticket's two wishes, were fixed in r0 and are still in the map. All 27 cells were looked at again.

## Routes

- Qufim Island exit to the east hall, by M-9, L-9, K-9, K-10, J-10: open, name and arrow clear, the sides past the exit solid. The crystal chain closes the hall to the north.
- East hall to the west hall, by J-9, I-9, H-9: open. The boulders read as things to walk round; the chain reads as a barrier, and the pale walls behind it as ground out of reach.
- West hall to the plateau by the north way, H-8, G-8, G-7, F-7: open; the covered part has open mouths. The trunk at its west mouth leaves the way free.
- West hall to the plateau by the south way, H-9, G-9, G-8, F-8, E-8: open; the covered part has open mouths.

## What the checks flag, and why it is fine

- lint, 6 loose ends: four are the ends of wall-17 and wall-18, which run on into the rock under the last links, as the handoffs say. The other two, wall-5 and wall-11, taper out where the game map's edge of the high ground ends.
- reach, 2 islands marked as meant: the cave floor behind the two hall chains. Nobody gets there, and its walls are pale (F-03).
- drops, 3: at 602,883 and 590,878 at the foot of the plateau's north wall; at 904,1169 a step of 1.5 yalms at the wall. Judged from the pictures, not in 3D.
- Holes of over 9 square yalms in the floor data with no outline: one, 14.1 square yalms at 613,911 to 634,925 in E-7. The texture map shows two thin crossed logs there, which W-08 leaves out.
- gone.md, 4 spots: all are the outlines of the old crystal shapes, which Akaden's remark takes out.

## Unsure

- The links are narrower than the real ridges, which are about 20 px wide in the halls. That is the size of the stencil, so I raised nothing.
- The pale cliff lines show a little through the pale end links of the two north chains, at about 462,869, 547,851, 680,845 and 796,846. It shows only close up.
- The boulder at 1004,1036 is drawn longer than the rock, as its outline has to reach the middle line of the chain. The remark asks for that.
- compose chose the dashes past the exit by itself. Other world maps with a cave at an exit may have the same.
- The arrow starts about 30 px after the drawn way ends. The game map has a similar space, so I raised nothing.
""")
