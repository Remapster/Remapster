import json
H=[
("ledges",["decorator","reviewer"],"Lines across the tunnels are banks 2 to 3.5 yalms high, measured in the height map, not stray walls. Full width: (1052,1118), (1378,1055), (928,668), (1053,744); the game map draws the first two. Half width, with a way past beside them: (1111,1178), (1303,1061). People can probably only drop down the full-width ones: high side north-east at (1052,1118), south-east at (1378,1055), north-east at (928,668) and at (1053,744). E-09 may ask for a red arrow there; that they work one way only is judged from the height, not tested in the game.",None),
("pond",["decorator","reviewer"],"The east half of the end chamber is left without floor on purpose: in 3D it shows a level waterline on the rock, lily pads and reeds, so it reads as a pond (about 182 yalm2, ground 2 to 3 yalms under the bank). The surveyor calls it a pit. Water belongs between the bank ledge-t504f0 and the outer wall. If the reviewer finds it dry, it becomes a pit instead.",[1050,1286,1082,1326]),
("shrine-drawn",["decorator","reviewer"],"Laid floor: a stairway climbs west from x 914 to a narrow platform in front of a solid round tower. The chamber's wall ends on the tower's front, so the chamber is about 10 px shorter in the west than on the game map. The platform is drawn some 3 px wider than it is, so that it stays open between its lines. Stairs run from about x 884 to 918, y 1274 to 1286; the tower stands west of x 874 and may be a landmark.",[860,1256,920,1304]),
("columns-drawn",["decorator","reviewer"],"The five closed rings in the great chamber are thick stone columns, about 5 yalms across, not holes. The game map has none of them. The thinner ones (at the foot of the stairway, in the north-east round hall) are left out as too small.",[944,1210,990,1354]),
("chamber-hollows",["decorator","reviewer"],"Not drawn in the great chamber: the low mounds either side of the stairway, whose edges are about 1 yalm, the dark shallow hollows with a few lily pads, and the fallen trunks and roots, which svgq reports as tall drops.",[880,1180,1002,1380]),
("north-exit",["reviewer"],"The way past the exit at (928,768) bends east, because the lower tunnel lies 24 px north of the cut. The game's data has nothing past the cut; the bend is chosen to stay clear and to point where the game map's arrow points.",[918,748,970,770]),
("hall-corner",["reviewer"],"The way past the passage at (1055,736) is approximate: on 68/5 the floor there is a strip along the edge of a large hall.",[1040,698,1074,750]),
]
o=[]
for i,f,t,b in H:
    e={"id":i,"for":f,"text":t}
    if b:e["applies_to"]={"box":b}
    o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer, map 68/3, round r0

No findings and no feedback in this round.

**Drawn.** All tunnels and chambers as one natural floor, from the traced lines, with the floor the game map leaves out in the north-east, south-east and far east. All four exits and three passages are open, with a short way past each.

**Moved or added on purpose**
- Closed the gaps in the traced lines at the west dead end (764,988) and north of the chamber at (862,977).
- Ledges at six banks 2 to 3.5 yalms high. The tracer had found only parts of two. The game map draws the ones at (1052,1118) and (1378,1055).
- The shrine: stairway and platform as laid floor; the chamber's wall ends on the tower's front. The platform is about 3 px wider than measured.
- Five thick columns in the great chamber.

**Left out on purpose.** Three tiny stray lines; the "upper pieces" (ceiling, roots, trunks); thin columns; the low mounds and hollows of the great chamber. `svgq finish` still reports drops, the tall ones at trunks and roots, and two loose ends, which are the open ends of the half-width banks.

**Unsure**
- The end chamber in the south-east (1066,1308): drawn as a pond without floor; the surveyor calls it a pit.
- Whether the four full-width banks can be climbed. The data joins the floor across them, but the height map shows them nearly upright.
- The ways past the exit at (928,768) and the passage at (1055,736) are chosen, not measured.
- The two round chambers are plain floor, as the surveyor says, though the data flags them as water.
""")
