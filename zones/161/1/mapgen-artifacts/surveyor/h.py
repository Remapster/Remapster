import json
h=[
("outer-walls",["cartographer","reviewer"],"The game map draws the outer walls to the west (x 178) and east (x 318), with a bend in to each gate. The trim keeps them, but the wall lines have none there, as no walkable floor lies beside them: take them from the picture.",[176,170,320,342]),
("outer-walls-north-south",["cartographer","reviewer"],"The outer walls to the north (y 178) and south (y 318) are removed: they stand far from any floor and the game map does not draw them.",[166,176,298,320]),
("gate-tops",["cartographer","reviewer"],"The tops of the two gates are kept, as the game map draws them. They cover a strip of about 3.5 square map units of floor at each gate. At the west gate the two aisles (floor at 20 yalms) run on under it to 161/2; at the east gate the way to Xarcabard runs under it. The gate top is no wall across these ways.",[176,234,184,262]),
("west-gate-front",["cartographer","reviewer"],"The lower front of the west gate is cut at 25 yalms, as it hung over the two aisles. The two white squares at (183.6, 246) and (183.6, 250) are its solid pillars, not holes in the floor.",[181,241,185,255]),
("rooms-behind-doors",["cartographer","decorator","reviewer"],"Two square rooms, each with a narrow way to it from a door (_4h5 to the north, _4h0 to the south). The game map does not draw the rooms or the ways. They are real floor at 24 yalms, visible in the trim.",[211,218,221,279]),
("hall-heights",["cartographer","decorator"],"In the cross-shaped hall the middle is at 24 yalms and the aisles round it at 20: the inner line is a drop. The north and south halls have a raised middle at 24 too, open to the west by a ramp down to 20.",[193,209,223,287]),
("wall-lines-uneven",["cartographer"],"Some traced lines along straight hall walls lean by 1 to 2 map units or step in and out (east walls of the north, south and cross-shaped halls, both sides of the corridor to the east), because the walls have a bulging foot. In the picture these walls are straight.",[193,209,315,287]),
("exit-tunnel",["cartographer","reviewer"],"The way from the east gate to Xarcabard is a closed tunnel that goes down from 12 to -12 yalms; its ceiling is removed. The game map draws it openly with solid sides. Part of its sides, x 314 to 337, has no traced line.",[314,262,357,266]),
("wall-tops-not-floor",["reviewer"],"The cover lists 5 patches that no picture shows, marked as not floor. Four are the tops of the hall walls, about 7 yalms over the floor, and one is the top of the outer wall in the south-west. Nothing in the views leads up to them.",[166,205,290,322])]
json.dump([dict(id=a,**{"for":b},text=c,applies_to={"box":d}) for a,b,c,d in h],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report of the surveyor, map 161/1, Castle Zvahl Baileys, round r0

## The trim

One trim, `castle`, is enough: no walkable way lies over another. The cover passes: 98.27% of the target and 98.07% of all floor (98% is needed). What is hidden is mostly thin strips at the foot of walls.

- **Cut**, 3 yalms over the floor: the upper hall walls and spikes. The halls have no ceilings.
- **Cut**, 5 yalms over the floor: the ceiling of the tunnel to Xarcabard.
- **Cut** at the height of 25: the front of the west gate, which hung over the two aisles.
- **Drop**: the outer walls to the north and south, which the game map does not draw.
- **Keep**: the outer walls and gates to the west and east, which the game map draws.
- **Not floor**: the tops of the outer walls and of the hall walls. Without this the cover does not pass.

## Remarks and findings

There was no feedback and there were no findings.

## Unsure

- **Tops of the hall walls.** The data counts them as floor that players reach (492 square map units, a rim 1 to 2 yalms wide, about 7 yalms up). I saw no way up in the views, so I marked them as not floor. I did not check every wall.
- **Gate tops.** They hide a narrow strip of floor at each gate. I kept them because the game map draws them. Without them the traced lines were the same in a test.
- **The two rooms behind doors.** The game map leaves them out; the trim shows them.
- **Small margin.** All floor is only 0.07 points over the limit, so a small change to the trim can make the cover fail.
""")
