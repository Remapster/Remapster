import json
p='out/drawing.svg'; s=open(p).read()
for a,x,y in (("M988,1184 L991,1178 L995,1177 L1000,1178 L1002,1184 L1001,1187 L997,1190 L993,1190 L990,1187 Z",995,1184),
              ("M1049,1128 L1051,1121 L1055,1120 L1060,1121 L1062,1127 L1061,1130 L1058,1133 L1053,1133 L1050,1130 Z",1055,1127)):
    assert s.count(a)==2
    s=s.replace(a,f"M{x-7},{y} A7,7 0 1 0 {x+7},{y} A7,7 0 1 0 {x-7},{y} Z")
open(p,'w').write(s)
json.dump([
 {"id":"rubble-pillars","for":["decorator","reviewer"],"applies_to":{"box":[984,1116,1064,1192]},
  "text":"Rows 1 and 2 of the brief: two solid rubble pillars stand from floor to ceiling where the original has thin posts. Each is a closed round wall, 14 px wide (about 9 yalm), with the floor cut out inside. The game map does not draw them; they are added on purpose, because a player walks round them. The ring of floor colour inside them in the texture is the hollow of the pillar, not floor."},
 {"id":"lamp-posts","for":["decorator","reviewer"],"applies_to":{"box":[1003,1131,1045,1173]},
  "text":"The four thin stone posts round the pool, near (1006, 1134), (1042, 1134), (1006, 1170) and (1042, 1170), have no wall line: they are small and are no change from the original in the brief. The drops check names them and the low rim of the pool."}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 99/3, round r0

There were no remarks and no findings.

## Changed

- Rows 1 and 2 of the brief: drew the two new rubble pillars in the hall (`wall-t730b8` at (1055, 1127), `wall-t5abdb` at (995, 1184)) as closed round walls, 14 px wide, and cut the floor out inside them. They stand from floor to ceiling and are about 9 yalm wide. The traced outlines have corners; I rounded them, which moves them by about 1 px, to go with the round pool and the curved walls of the hall.

## Left as it was

- Everything else is the approved drawing of the original. No exits are listed, and the ways to 99/2 and 99/4 stay open.
- The four thin posts round the pool and its low rim have no line of their own, as in the original. They are what the drops check still names.
- No floor or line for the emblems on the walls of the hall.

## Unsure

- The game map does not draw the pillars. If the editors want only what it shows, take out both walls and their holes in `floor-3`.
""")
