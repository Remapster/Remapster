import json
R=["cartographer","reviewer"]; A=R+["decorator"]
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
e("southeast-cave",R,"This cave is part of the map and people get there: ivy climbs the 10 yalm wall at its north end. The data counts it as floor nobody reaches, only because climbing is not walking. The game map draws it like the rest, so draw it with full lines, not data-unreached. The wall lines have none around it: take its outline and the rock in its middle (321 to 331, 316 to 324) from the picture and the game map. The two notches at (330, 309) and (332, 331) are made by the trim; the game map has a smooth wall there.",[297,295,359,335]),
e("ivy-drops",A,"Two drops of about 10 yalm cross the way from wall to wall, each climbed by ivy. At y 296 (x 298 to 307) the north side is the low one, about -40, and the south side -30; at y 328 (x 250 to 260) the north side is again -40 and the south side -30. The preview has a line at the first and none at the second: draw the ledge at both. The game map draws neither.",[249,294,309,330]),
e("lava-pits",A,"The white holes in the floor are pits with glowing sides, not rock pillars. The data has no surface in them. The game map fills them red. Five small ones near (256, 183), (336, 168), (320, 200), (288, 230), (303, 246), and four large ones near (207, 220), (259, 216), (347, 247), (335, 260). The red shapes behind the walls at the large ones, such as at (206, 213), are the bottom of the pit running on under the rock: no floor. The wall lines go round them and are wrong there; the chamber's wall runs between pit and red shape. The brief's floor nobody reaches at the four large pits is only their invisible cover.",[199,163,358,271]),
e("east-pool",A,"The round east end of this chamber is a pool: its surface lies at -33, about 2.5 yalm under the floor west of x 363. The game map draws it green. The data does not mark it as water, so no shore is measured; the line at x 363 is its shore. Nobody walks in it.",[362,199,383,217]),
e("exit-ends",R,"The trim cuts the ways short past the four exits, since the floor climbs there and nobody walks it. The game map draws them further, and the untrimmed picture (--trim none) shows their shape: to about (209, 152) at Morimar Basalt Fields, (317, 344) and (237, 392) at Yahse Hunting Grounds. The way to Cirdas Caverns shows whole, to (127, 358).",[125,133,319,395]),
e("wall-burrows",R,"The short spikes around the chambers are small burrows high in the walls, not floor. The trim removes those that lie higher than 3 yalm over the floor, so only some show. The game map draws them all as a ragged wall; the untrimmed picture has every one.",[188,162,372,284]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Moh Gates, 269/1: surveyor, r0

One trim, `caves`, shows the whole dungeon: no real floor lies over other floor. The cover passes: 99.7% of the target, 99.68% of all reached floor.

## What is removed
- Everything more than 3 yalm over the floor, which is the cave ceilings. This cut is written as four boxes that leave out the south-east cave.
- In the south-east cave, everything above the height -26.5. People reach it by climbing ivy, so the data counts its floor as unreached; a cut over the floor alone measured from the wrong floor and took the cave away. The game map draws it.

## Floor no picture shows
Eight patches are left, none of them walked on:
- Four are the ways past the exits. The game map draws them; see `exit-ends`.
- Four are the invisible covers of the large lava pits; see `lava-pits`.

## Remarks and findings
None this round.

## Unsure
- The south-east cave is not in the trim's target, as the target takes no unreached floor. The cover does not measure it; I judged it by eye beside the game map.
- The wall lines have none around that cave, and none at the drop at y 328. I tried no tracing setting for them; the handoff tells the cartographer.
- The pool in the east is water by the game map's colour only.
""")
