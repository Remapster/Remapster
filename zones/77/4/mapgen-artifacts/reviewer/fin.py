import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows the one storey of halls and corridors as the data has it: walls are straight and joined, all 10 listed doors are open, and the partitions of the six halls match the traced walls. Every hall can be reached. One low finding on the line of the round base in H-8."
d['coverage']['H-8']="door _25w at 984,1024 open; round base and pillar at their true place, but with a darker line than the great hall's bases (finding)"
d['coverage']['F-5']="doorway from the corridor open, partition wall-t753ab ends at its pillar; wall-t1fe60 across the unlisted door is right by E-01: in 3D closed leaves fill it on both sides"
d['new']=[{"role":"decorator","cell":"H-8/d3","box":[1046,1006,1082,1042],"ids":["round-base","round-base-pillar"],"severity":"low","category":"design","title":"The round base has a darker line than the like bases of the great hall",
"text":"round-base and round-base-pillar are rm-s-building, nearly as dark and wide as a wall. The four bases of the great hall (base-nw, base-ne, base-sw, base-se) and their pillars, the same kind of thing and also half a yalm high, are the thinner, lighter rm-s-decoration. So the ring in H-8 reads as a wall round the pillar, though its base is a low step and counted as floor. One kind of thing has one style (Z-01): give round-base and round-base-pillar the class rm-s-decoration too, and keep their shape, place and the paper fill of the pillar."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 77/4, Nyzul Isle

All 53 cells were looked at. One finding, low: the line of the round base in H-8.

## Routes

The map has no exit and no passage, so the walk starts in the great hall.

- Great hall (E-7 to G-9) north to the hall F-5, on by the corridor F-4 to the hall G-4 and by the corridor H-4 to the hall H-5: every doorway reads as open. The line across the doorway at (824, 704) reads as shut; cleared up in 3D, closed door leaves fill it on both sides.
- Hall H-5 west to the hall G-5: open at (912, 704), a dead end, as the door on its west side is shut and the wall to G-4 is solid in 3D.
- Hall H-5 east by the corridor I-5 to the hall J-7, on by the corridor K-7 to the hall J-8 and by the corridor K-9 to the hall J-9: open all the way; the partitions leave ways round their ends.
- Great hall east to the hall H-8, from there north by the corridor H-7 to the hall J-7 and south by the corridor H-9 to the hall J-9: open. The dark ring in H-8 could be taken for a wall: raised.
- Hall J-9 south by the corridor J-10 to the hall H-10, west to the halls G-10 and F-10, and north to the great hall: open.
- Hall F-10 by the corridor F-12 to the hall G-12 and by the corridor H-12 to the hall H-10: open. No way between G-10 and G-12: solid wall in 3D.

## What the tools flagged

- lint: 18 loose ends. All are free ends of partitions at a pillar, where people pass round them. The drawn partitions were compared with the traced walls of all six halls and match, also where the north and south halls differ (F-5 and F-10). They keep their full width at the end, which is right, as each ends at a pillar.
- reach: one island, meant (no-exits). doors, drops, labels, leaders, decor-check: nothing.

## Unsure

- Whether the door at (824, 704) ever opens in the game. Its leaves look the same as those of the listed doors, but the data has no door there. An editor has to say (handoff closed-door-f5-g5); if it opens, wall-t1fe60 goes.
- There is no game map to compare with, so landmarks and names could only be checked against the data.
""")
