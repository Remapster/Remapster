import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['H-9']="Junction open on all four sides, walls join; the free rock at (1010, 1201) is not drawn, see the finding"
d['summary']="Both changed remarks are followed: a two-way arrow at each climb and full lines on the east shore of the south pool. The caves, five exits and three pools match the game map and the data, every way is open, and the two ledges now have their shadow. One fault: the one large free rock, at the junction in H-9, is not drawn."
d['remarks']={
"cartographer:east-shore-full-lines":"followed: wall-8 and wall-17 have full strength, the shore is the thin line of a pond, no sign of a crossing",
"decorator:climbs-two-way-arrows":"followed: climb.west at (852, 1156) and climb.east at (915, 1219), size 0.5, one head on each level; the ledges run from wall to wall",
"reviewer:east-shore-full-lines":"taken as wanted: no finding on the full lines, none asking for a sign of the crossing"}
d['new']=[{"role":"cartographer","cell":"H-9/b4","box":[1004,1193,1017,1209],"ids":["floor-1"],"severity":"medium","category":"missing",
"title":"The free rock in the junction is not drawn",
"text":"A rock column stands free in this junction, centre (1010, 1201), and people walk round it. The hole in the walkable floor is 10 by 13 px (about 43 square yalms), the height map has the same gap at x 1005 to 1015, y 1194 to 1207, the texture shows its foot, and mg view shows a thick column up to the roof; the brief lists it as a wall 7.2 yalm high at (1012, 1204). W-08 on the dungeon page (2026-12-30) wants a free rock from about 10 px across drawn, also where the game map leaves it out. The handoff rock-columns is older and gives the columns as 6 to 8 px; this one is larger and not among its examples. Right: one closed rm-s-wall outline round the rock with the floor taken out inside, so that bare paper shows, and no data-hole mark. Keep it clear of wall-t70ab0, whose line runs about 4 px south of the rock. The other columns are smaller, at most 10 by 8 or 7 by 10 px, and may stay out."}]
d['changes']=[{"id":"F002","status":"fixed","why":"The ground north of ledge-tc9130 and of ledge-1 is now darker at the line and fades out northwards, and the drop group in map.svg is no longer empty."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of 268/1, Sih Gates (regeneration ticket)

All 47 cells looked at. The changes asked for by the feedback are in the map: the two-way arrows at both climbs and the full lines on the east shore of the south pool. F002, the missing shadow at the two ledges, is fixed. One new finding, medium, for the cartographer: the large free rock in the junction in H-9 is not drawn.

## Routes

- Cirdas Caverns to the north-west chamber: C-5, D-5, D-6 (both sides of the loop), E-6, F-6, F-7, G-6. Clear.
- Ceizak Battlegrounds (north) to the same chamber: G-4, G-5, G-6. Clear. The dead end H-5, H-6 is closed.
- North-west chamber to Ceizak Battlegrounds (east): G-6, H-6, I-7, I-6, J-5. Clear, open at the gate in I-7.
- North-west chamber to Foret de Hennetiel (west exit): G-7, G-8, G-9, F-10, F-11. The ledge in G-9 has its two-way arrow and reads as a climb.
- Junction in H-9 to the same exit: H-9, G-9, G-10, F-10, F-11. The ledge in G-10 likewise.
- I-7 to Foret de Hennetiel (east exit): H-7, H-8, H-9, H-10, H-11. Raised: the rock in H-9.
- H-8 to the north pool, the dead ends and the east pool: I-9, I-8, J-8, then K-7, J-9, K-8, or K-9 to L-9. Clear, open at the gate in I-9.
- H-9 to the east cave and to the south pool: I-10, then J-10 to K-10, or I-11 to J-11. Clear. The ground beyond the pool in K-11 has no way on foot; that is wanted (east-shore-full-lines).

## Unsure

- **The limit for free rocks.** W-08 says "about 10 px". Only the rock in H-9 is over it both ways, 10 by 13 px in the floor data. Those at (1314, 1274), (1247, 1016), (1204, 984) and (863, 847) reach 10 px one way only, and I left them out. An editor may see that otherwise.
- **The climbs.** By the remark, people get down on foot, and up only with a key item; the way up was not tried in the game. The two-way arrow is what the remark asks for.
- **Tools.** `doors` flags _7g0 and _7g2, but the wider doors _7g1 and _7g3 at the same places are open. The drops with no line are 1.7 yalm at most and up to 2.8 yalm long, at the feet of walls and columns.
''')
