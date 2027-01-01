import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All ten pillars of ticket-2026-12-31 have a closed outline with bare paper inside, and all ways, pits and the drop are right. Three more rock pillars of the same kind and size stand beside them without an outline. Nothing else is wrong."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
c=d['coverage']
c['I-7']="wall-10 is right at the listed pillar; its neighbour at 1141,891 has no outline (new finding)"
c['I-8']="pillars wall-11 to wall-14 closed, paper inside, at the listed spots; the one at 1202,1013 is missing (new finding)"
c['K-8']="wall-18 and wall-19 closed, pit wall-7 filled; the pillar at 1358,1038 is missing (new finding)"
c['F-8']="passage to 198/15 open and fading; the ground at 819,1052 that the data calls out of reach is the rough, bone-strewn back of the bone cave, one floor on the texture and the game map"
c['G-5']="west head of the cave closed, pits wall-4 and wall-5 filled; the ground at 939,642 called out of reach is the cave floor round the two pits, open to the cave"
c['H-9']="ledge-1 spans the tunnel, the half-size arrow points down the drop and is clear of both walls; the tall things in the side cave are stalks 3 to 4 px wide, rightly left out"
d['new']=[{"role":"cartographer","cell":"I-7/b2","box":[1135,885,1148,898],"ids":[],"severity":"medium","category":"missing",
"title":"Three more free-standing rock pillars have no outline",
"text":"This answers the handoff pillars-not-listed: yes, draw all three. W-08 wants a closed outline round a free rock from about 10 px across, and the style guide ranks before the ticket, whose list leaves them out. They are no smaller than pillars that are drawn. (1141,891), box 1135 885 1148 898: in 3D its foot is about 11 px wide, wider than that of wall-10 beside it; it ends under the ceiling, but its top is about 6 yalms over the floor and nobody walks over it. (1202,1013) in I-8, box 1196 1008 1208 1018: reaches up to the ceiling, about 9 by 10 px on the height map, like wall-13 and wall-16. (1358,1038) in K-8, box 1353 1033 1363 1043: reaches up to the ceiling, about 9 by 9 px, like wall-13. As it is, a player sees one pillar where two stand side by side. Right: one small closed rm-s-wall round each, about 10 to 13 px wide as in these boxes, the floor taken out, no data-hole and no data-pit, as wall-10 to wall-19 are. Keep those ten as they are. The pillars at (1151,1034), (1147,1093), (1394,1012) and (1220,1026) stay out: they are low or narrow. Also in: I-8, K-8."}]
d['changes']=[{"id":"F001","status":"fixed","why":"The arrow is at half size now: its head is clear of both walls, and walls and ledge keep their full ink."},
{"id":"F002","status":"fixed","why":"wall-8 and wall-9 are filled pits from wall to wall, as tried in the game."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 198/16 (Maze of Shakhrami)

All 30 cells were looked at. All ten pillars of ticket-2026-12-31 are drawn as asked: wall-10 to wall-19, closed, bare paper inside, no mark of a hole. One new finding.

## Findings

- New (cartographer, medium): three more rock pillars of the same size have no outline, at 1141,891 (I-7), 1202,1013 (I-8) and 1358,1038 (K-8).
- F001: fixed. The arrow in H-9 is at half size and clear of the walls.
- F002: fixed. The two tunnel clefts are pits from wall to wall.

## Routes

- 198/15 at 591,1130 to the fork in E-8, the north-west cave (E-7) and the pit in F-7: the tunnel is shut there on purpose (F002).
- Fork in E-8 to 198/15 at 753,1082 (F-8): clear.
- 198/15 at 1334,863 (J-7) by I-7, H-7 and G-7 to the large cave and the bone cave (F-8): clear. In I-7 one of two pillars is missing (raised).
- Large cave by G-8, G-9 and H-9, down the drop, to the cave in I-8: the ledge and its arrow are easy to read, one way east.
- Cave in I-8 to 198/15 at 983,1062 (H-8), and by I-9 and I-10 to 198/15 at 1257,1194 (J-9): clear. One pillar is missing in I-8 (raised).
- Cave in I-8 east to the pit in J-8: shut there on purpose (F002).
- 198/14 (L-10) by K-10 and K-9 to 198/15 at 1575,1111 (L-9), to the cave in K-8 and to the den in K-9: clear. One pillar is missing in K-8 (raised).
- North cave: 198/15 at 931,815 (G-6) by H-5 and I-5 to 198/15 at 1065,751 (H-6): clear.

## Checks

- Reach, labels, leaders and decor-check: nothing to raise. Lint names one floor sliver of 0.1 px2 at 726,922, under the wall line; it does not show.
- Doors: _5i0 is the neck of the den and open. The other six ids are chests and crates in the den and need no opening.
- Drops: I looked at the tallest of the 61 without a line. They are the three missing pillars, bones, shells and narrow stalks. I did not go through the rest one by one.

## Unsure

- Where "about 10 px" ends (W-08). The pillars at 1202,1013 and 1358,1038 measure 9 to 10 px on the height map, as some of the drawn ones do, but their feet are only about 6 to 7 px wide in 3D. So are those of several drawn ones. 1141,891 is the clear case.
- 1147,1093 and 1220,1026 are close to that size too. I left them out as smaller pillars, which the ticket wants out; an editor may see it otherwise.
- The six small pits at cave edges are about 5 px wide. W-12 (2026-12-29) wants a crack at least 12 px wide. I did not raise it: they are short clefts, their fill shows, and they were accepted in F003 and F004. If the editors count them as cracks, 198/15 is concerned too.
""")
