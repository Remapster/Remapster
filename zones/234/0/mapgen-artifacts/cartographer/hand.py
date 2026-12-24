import json
H=[("gold-rooms",["decorator","reviewer"],"All thirteen rooms of the brief (259 to 271) lie in buildings the game map fills with gold, so by R-06 none has an outline or a door gap; svgq doors calls them shut or without a line on purpose. The street walls run unbroken past them. The cellars 264, 268 and 270 lie partly under the walkways and show nowhere. Gold shapes to draw: the inn block and the row north of Ore Street, the armour and knickknack block, the shops south of Ore Street, the guild, the auction house, the stables and its round tower, the Depot, the block north of it, the shed at 716,814 and the two mounds in the Zeruhn yard.",[966,636,1510,980]),
("ramp-towers",["decorator","reviewer"],"Two round towers stand at the top of the ramp into Ore Street, centres about 971,719 and 971,752, radius about 7 (the game map draws two equal rings). I drew no box for them: the north edge of the ramp ends at 971,723 inside the north ring, the walls of the south one meet at 966,749. Both rings should be filled so that they cover these line ends. Keep the ways at y 706-712 and y 727-745 open.",[960,708,982,762]),
("gallery-over-street",["decorator","reviewer"],"The bar at x 810 to 842 is the timber and brick gallery from the block north of the Depot to the Depot. Nobody reaches it, the street runs under it; the game map draws it, so it stays, at half opacity (F-06, F-03). Its north end lies under the gold block (y 766), its south end at the Depot (y 883). It is no wall across the street.",[806,762,846,886]),
("channel",["decorator","reviewer"],"The sunken channel round the Depot has a line on each long side and no floor in it: the data has water there at -0.46 over a bed at -4, the game map shows no water. Decide on the water; without it the strip stays paper.",[780,872,922,964]),
("ore-street-levels",["decorator","reviewer"],"The ramp, the trench and the passage under the stairwell are at -7; walkways and bridges at 0. Dashed lines are trench walls under a bridge or walkway. svgq reach counts the trench as islands because bridge edges are solid; the way is open under each bridge. Stairs: the plank ramp at 976 to 1010, 723 to 749 and a stair in the west half of the stairwell, 1179 to 1195, 762 to 794, going down to the south.",[966,700,1390,950]),
("timber-decks",["decorator","reviewer"],"Three timber decks 3.5 yalm high that people climb; the game map leaves them out, the floor data has them. Each is open at the foot of its stair or ramp: 934,790-802 (from the west), 581,820-832 (from the east), 687-699,1047 (from the north). The ground runs on under them.",[552,760,968,1080]),
("stairs",["decorator"],"Stairs I left as plain floor: three flights of the auction terrace (1014-1046, 1074-1102 and 1130-1162, y 1038 to 1064); the steps round the South Gate terrace (y 1155 to 1168 and x 1098 to 1110, about 1 yalm, so no ledge); the low steps in the Mog Court west of the plinth.",[973,1036,1400,1248]),
("yard-mounds",["decorator","reviewer"],"The two fenced shapes in the Zeruhn yard are heaps of dark ore behind a fence. The game map fills them with gold, so the fence is drawn closed and nothing shows a way in.",[566,912,668,1088]),
("depot-lane",["reviewer"],"The lane west of the Depot climbs from 0 to 14 and ends at y 1093, where the floor people reach ends; the game map draws a bit more beyond it. The covered way at 8 yalm runs from it through the Depot; its dashed sides should show over the gold.",[727,944,936,1142]),
("mog-doors",["decorator","reviewer"],"The Residential Area is entered by three narrow doors in the east wall of the Mog Court (y 1039-1047, 1059-1066, 1078-1085), each with a very shallow way (E-07). svgq reach calls the exit shut only because it looks for one 64 px mouth. The rectangle at 1390 to 1406 is the raised plinth, floor nobody walks on.",[1386,1024,1490,1100]),
("south-gate-towers",["decorator"],"The two gate towers of the game map, about 1005,1250 and 1070,1250, are yours; the road at 1024 to 1049 must stay open between them.",[990,1230,1086,1270]),
("tone",["reviewer"],"Heights set with mg tone: -27, 3, 93. With 0 as the main floor the trench at -7 got the same tone as the walkways; with 3 it is one step darker and the square stays plain.",[966,700,1390,950]),
("cliffs",["reviewer"],"The natural lines outside the town (north-west, south-west, south-east, round the Mog Court) follow the game map; no floor or traced line lies there.",[500,440,1610,1310])]
json.dump([dict(id=i,**{'for':f},text=t,applies_to={'box':b}) for i,f,t,b in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Bastok Mines, 234/0, round r0

There were no remarks and no open findings. I drew the map anew from the traced lines, both trims and the game map.

## What I drew
- The streets, the Depot side, the Zeruhn yard, Ore Street on both levels, the auction terrace, the stable yard, the South Gate and the Mog Court.
- Natural ground and uneven walls in the Zeruhn yard; laid floor and straight walls elsewhere. The stable yard is natural ground between built walls.
- Three timber decks people can climb, which the game map leaves out.
- The covered way through the Depot, and the gallery over the street that nobody reaches.
- The cliffs round the town, from the game map.

## Kept from earlier findings
- F001: the wall by the shed meets it, no notch.
- F002: the ramp into Ore Street is open at the top and runs on under the stair bar.
- F003: nothing cuts the north walkway at x 1050.
- F004: the walkway runs unbroken over the passage at x 1179 to 1214.
- F005: nothing crosses room 265. It has no outline now (R-06).
- F006: the channel is closed at its south end by straight lines.
- F007: the plinth in the Mog Court is one rectangle.

## Left out on purpose
- All room outlines, 259 to 271: the game map fills every one of these buildings with gold (R-06).
- The narrow brick copings along the trench: one line stands for each.
- Crates, posts, door niches and the counter lines of the shops.
- The way past the top of the lane west of the Depot, which nobody reaches.

## Checks
- svgq reach, doors and lint still report points. Reach: trench parts between bridges, the fenced mounds, the plinth, the strip behind the stable tower and the three narrow Mog House doors. Doors: the gold buildings. Lint: stair openings and cliffs that end in the open.

## Unsure
- Whether the channel round the Depot holds water: the data says yes, the game map shows none.
- Whether the gallery over the street helps or gets in the way of reading the street.
- Whether the timber decks are worth their lines, as the game map has none.
- Ground at 8 to 14 yalm (the Depot terrace, the mine mouth) keeps the plain tone; a lighter step there is not possible within the limits of mg tone together with a darker Ore Street.
''')
