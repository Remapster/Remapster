import json
B=lambda *b:{"box":list(b)}
A=["decorator","reviewer"]
h=[
("shore-line",A,"The shore of the beaches is drawn at y 1230 and x 1391, where the pale sand ends in the texture, 9 to 12 px past the end of the walkable floor (y 1219, x 1379). The shallow strips of the water table (y 1219 to 1230, x 1379 to 1390) lie under this floor on purpose: they show as sand. The sea starts at this line.",B(806,1205,1010,1232)),
("sea-ways",A,"Three covered ways run under the headlands, dashed on both sides: from the west beach to Bibiki Bay (780 to 816, 1217 to 1225), between the two southern beaches (882 to 914, 1217 to 1225), and from the east beach to the Labyrinth of Onzozo (1378 to 1387, 780 to 816). The cliff lines are open at their mouths. The way to Bibiki Bay is entered from the beach at (814, 1221), not from the headland above.",B(780,1205,914,1230)),
("onzozo-way",A,"The way to the Labyrinth of Onzozo: a covered way with dashed sides under the headland, mouth at (1383, 816) on the beach. The floor past the exit lies over the headland's own floor and hardly shows.",B(1374,755,1392,820)),
("bibiki-label",["decorator"],"The label and arrow of Bibiki Bay belong to the covered way's mouth at (816, 1221); by default the arrow starts far to the west.",B(600,1200,820,1250)),
("shakrami-way",A,"The way to the Maze of Shakrami is a cave under mountains, drawn as a covered way from (765, 733) to the exit at (736, 708). The game map does not draw it.",B(704,672,772,736)),
("outer-lands",A,"The coast strips and islands nobody reaches are floor, as the game map tints them. Their coast has full strength, as all coast; only the inner edges against the mountains step back (data-unreached). reach names them islands: that is right.",None),
("mhaura-coast",A,"South of y 1429 the data has no land. The coast from (1120, 1429) round the tip at (1290, 1534) to (1286, 1426) is taken from the game map. The land inside stays paper, as there.",B(1100,1390,1310,1540)),
("mountains",["decorator"],"The three large outlines inside the floor, at (965, 815), (865, 975) and (810, 800), are mountains: the game map fills them with peaks. The small closed outlines are rocks people walk round.",B(740,730,1055,1055)),
("outpost",["decorator"],"The small square is the solid building of the outpost; nobody can enter it. Laid ground does not surround it.",B(630,920,650,936)),
("short-banks",["reviewer"],"The short lines in the open stand where a bank is too steep to walk; between them people pass, so their ends are free on purpose. The four at x 1233 and those at (701, 1104), (1233, 1021), (1277, 1038) and (1297, 1049) keep F004 and F005.",None),
("widened-ways",["reviewer"],"Narrow ways were widened to about 12 px so that floor shows between the walls: the way to the southwest overlook at (721, 1197) (F003), the roads at (822, 757), (905, 754), (1030, 777), (813, 1047) and (884, 1040), and the way to Mhaura.",None),
("hillocks",A,"Three thin arches at (1169, 865), (1184, 961) and (1328, 927) mark round hillocks about 8 yalm high that people walk over.",B(1120,855,1380,990)),
]
json.dump([dict(id=i,**{"for":f},text=t,**({"applies_to":b} if b else {})) for i,f,t,b in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Buburimu Peninsula (118/0), round r0

There was no feedback and no open finding, so there are no replies.

## What I did
- One floor for all the ground people walk, with its edge on the wall lines. The lines come from the walkable floor and keep the ids of the traced lines along them.
- The cliffs over the three beaches are one line each, at the top edge, open where people walk down, as on the game map.
- The ways to Bibiki Bay, the Labyrinth of Onzozo and the Maze of Shakrami, and the way between the two southern beaches, are covered ways with dashed sides.
- The coast strips and islands nobody reaches are drawn as on the game map. The south coast of the Mhaura land follows the game map, as the data ends there.
- Twelve mid-sized rocks are outlined; smaller ones are left out.

## Kept from earlier runs
- F003: the way to the southwest overlook is about 12 px wide and open.
- F004: the short bank line stands at (701, 1104) to (708, 1105).
- F005: the bank lines stand only at the breaks in the walkable floor, the four short ones at x 1233 too.

## Moved or left out on purpose
- Narrow ways are widened to about 12 px.
- Left out: the edges of the data in the sea, the lines on mountains nobody reaches, the feet of the beach cliffs.

## Unsure
- The shore is drawn where the sand ends, 9 to 12 px past the walkable floor. The water data starts nearer the land.
- The shore has a line across the open beaches, as the style guide asks. The game map only fades there.
- The floor past the exits to Bibiki Bay and the Labyrinth of Onzozo hardly shows: compose gives it no thin sides there.
- The short bank lines on the plain are very small marks. They are true, but may read as specks.
''')
