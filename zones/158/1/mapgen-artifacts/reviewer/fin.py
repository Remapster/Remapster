import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The storey is complete and reads well: halls, corridors, the three doors, the lift and its label are in place, and the plain round walls look drawn. One way is shut to the eye: the corridor to the east spiral stairs ends at a solid wall. The round platform in the north-west hall and the water basin have lost the shapes the game map gives them."
d["coverage"].update({
"F-6":"the round platform is a lopsided polygon (finding); its two free line ends flagged by lint stand on both sides of the steps and are fine; hall wall clean",
"H-8":"lift ring and label clear; no line at _4e2 and _4e3 is right, they lie in the floor; the drops listed here belong to the ledge under the hall; the unbroken north-west wall agrees with the 3D view",
"I-9":"basin at the right place but without its neck and round end (finding, low); treads of the east stairs clean",
"J-9":"the outer ring of the east stairs closes the corridor mouth (finding)",
"F-10":"upper end of the west stairs is open at the cut of the data, right by E-01; dashed end wall of the lower floor right by F-07",
"G-9":"great hall clean; the free end at 832,1197 that lint lists is the open side of the low core, meant by handoff ramp-core"})
d["new"]=[
{"role":"cartographer","cell":"J-9/b4","box":[1238,1160,1276,1202],"ids":["wall-t2a955"],"severity":"high","category":"wrong",
"title":"wall-t2a955 closes the corridor mouth at the east spiral stairs",
"text":"The corridor from the east side hall ends at a solid wall line, the arc of wall-t2a955 from (1242,1165) to (1270,1197). With the ring closed all round, the stairs look like a separate round thing and the corridor like a dead end. In 3D, from (1276,1160) at eye height, the mouth is wide open and the level floor runs on to the foot of the stairs, just as in the west. The handoff east-mouth explains the line as the edge of the upper flight about 14 yalms above; a player cannot tell that from a full wall across the way they walk, and W-04 lets no wall cross such a way. Right: end wall-t2a955 at (1242,1165) and at (1270,1197), on the corridor's two walls, and leave the arc between them open, so that corridor and stairs join as at the west stairs in F-9. The rest of the ring, the dashed wall-20 and the inner ring wall-t6acdd stay. If the edge of the upper flight is to show at all, it must not read as a wall across the mouth."},
{"role":"cartographer","cell":"F-6/d4","box":[794,794,840,840],"ids":["ledge-t2dda8"],"severity":"medium","category":"correctness",
"title":"The round platform in the north-west hall is a lopsided polygon",
"text":"ledge-t2dda8 draws the platform with seven uneven corners, its longest point to the west, and the line runs into the steps without a break in shape. The game map draws a clear ring with a small square on its south-east side, and the texture shows a round pattern centred at about (811,811); the height map has the raised floor round that same centre. It is the one landmark inside a hall, and even on the whole map it reads as a crooked blob. Right: an even arc round about (811,811), radius about 15 px by the height map, open to the south-east only as wide as the steps, with the two short straight side walls of the steps starting at the ends of the arc. The ends of the side walls and the treads can stay where they are."},
{"role":"cartographer","cell":"I-9/c3","box":[1110,1108,1184,1184],"ids":["wall-t97bd2","wall-3"],"severity":"low","category":"correctness",
"title":"The basin south-east of the great hall has lost its neck",
"text":"The outline is one long block that only widens a little. The game map draws a narrow channel that opens into a wider, rounded end in the south-east. The data has the same form: in the texture the dark bottom is narrow between two pairs of pillar bases, at about (1147,1131) and (1156,1140) on one side and (1131,1146) and (1140,1155) on the other, and widens behind them. Right: bring the two long sides of wall-t97bd2 in to the inner faces of those bases, and step out to the present width behind them, in few points. Keep it clear of the east stairs' ring. The decorator's water-alcove then has to follow the new outline."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 158/1

Three findings, all for the cartographer: one high, one medium, one low. All 24 cells were looked at.

## What I am unsure of

- **East stairs (J-9).** The line across the corridor is the true edge of the upper flight, so F-07 (solid edges of what lies above) speaks for it and W-04 (no wall across a way) against it. I put the way people walk first. An editor may prefer another sign for stairs that wind over their own mouth.
- **West stairs (F-10).** The upper end, at about 156 yalms, runs without a line into the corridor floor at about 143.5. That follows from the cut of the data and E-01, so it is no finding, but both ends of the stairs look as if they start at the corridor.
- **Basin (I-9).** Water or dry is not settled. The game map fills it grey-green and the data flags it as water; the brief's table says plain ground. From the hall in 3D it is a recess behind a low sill, and its bottom does not show. I left it as water.
- **Severity of the platform (F-6).** Medium, because it is a landmark of the game map; it misleads nobody.

## Looked at and left

- The game map runs the great hall's north-west wall farther out. In 3D the wall is unbroken where the map draws it.
- The two spiral ways have real steps in 3D, so treads are right.
- The passages to other maps have no label: E-04 and P-01.
- The ledge and shaft under the great hall are not drawn; the hall floor covers them.
""")
