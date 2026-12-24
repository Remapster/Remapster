import json,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out','review-delta.json')
d=json.load(open(p))
d["coverage"]["M-13"]="only the compass of the game map lies here; it is not built yet (P-01), so the empty cell is right"
d["summary"]="The map has the game map's whole composition, and its walls, gold buildings, stairs, beds and labels are in place; both exits are reached. One fault misleads: the outlines of the embassy rooms, 9 yalms under the plaza, are solid lines on the open plaza, and one of them runs across the only way in from Upper Jeuno. The other findings are small blemishes."
d["new"]=[
{"role":"cartographer","cell":"I-9/b2","box":[892,1056,1158,1296],
 "ids":["floor-12","floor-13","floor-14","floor-15","floor-16","floor-17","floor-18","floor-19","floor-20"],
 "severity":"high","category":"readability","title":"Outlines of the sunk embassy rooms read as walls across the open plaza",
 "text":"The rooms 431 to 436 and their three back passages lie at -9, under a plaza that is flat at 0 (height:plaza; texture:plaza shows unbroken paving). Their outlines are solid, in the walls' colour and nearly as thick (2.5 against 3 px), so they look like walls standing on the plaza. Worst is floor-12 (room 431): its south side, y 1287 to 1296 from x 1011 to 1069, closes the whole way in from Upper Jeuno (x 1012 to 1040). floor-16 and floor-17 with floor-19 fill most of the east plaza between the court's edge and the bed, floor-14, floor-15 and floor-18 the west plaza, floor-13 and floor-20 the south-east corner. The game map draws the plaza open at all these places. The short ways from the lower court to doors _6r0, _6r3 and _6r6 are already dashed where the plaza covers them, and then turn solid at the door though the same plaza goes on over them. What right looks like: every stretch of these outlines that has plaza floor over it is dashed, as F-07 has it for a whole level under another and L-05 for any covered line; it stays solid only where nothing lies over it, such as where rooms 432 and 434 stick out past the plaza's edge. Keep the rooms, their shape and their door openings. The class rm-s-room_below is dashed by compose only under an upper room, so look at the result; walls-hidden, as you use it for the ways to the doors, may be what does it. This goes further than F006, which had the traced walls removed. Also in: I-8, G-9, G-10, H-10, I-10."},
{"role":"cartographer","cell":"J-6/c2","box":[865,644,1409,1406],
 "ids":["wall-3","wall-t28f67","wall-tc1bc6","wall-tfb98f","wall-t792f4","wall-t84381"],
 "severity":"low","category":"design","title":"The arc and the oval bend in visible corners beside the smooth outer rings",
 "text":"wall-3 and wall-t28f67 (the arc) and the two outer lines on each side of the oval are drawn as straight pieces of about 20 to 35 px, so every joint shows as a corner, for instance at (1384, 887) and (1409, 1020). The outer rings beside them are true circles, and the game map draws the arc and the oval as smooth curves (M-02). What right looks like: the same course and the same ends, drawn as curves. The notches of the oval at its north and south and its inner line keep their corners. Also in: I-5, J-5, G-6, I-6, G-7, I-7, K-6, J-7, K-7, K-8, J-9, K-9, J-10, H-11, I-11, J-11."},
{"role":"decorator","cell":"G-9/c3","box":[892,1158,1069,1296],
 "ids":["embassy-sandoria","embassy-bastok"],
 "severity":"low","category":"design","title":"Two embassy leaders end or run against their room's outline",
 "text":"The dot of embassy-sandoria is at (902, 1168), 4 px from the inner corner of room 433's outline, and does not stand clearly in the room. The leader of embassy-bastok passes through the notch of room 431's outline at (1024, 1287) and runs beside that line for 24 px (svgq leaders; N-11: never along a line). What right looks like: the San d'Oria dot well inside room 433, about (930, 1184), between the small bed and the door, where the game map's leader points too; and the Bastok leader crossing the outline of room 431 once, cleanly, by a small move of its anchor inside the room. The labels stay where they are. Also in: H-10."},
{"role":"decorator","cell":"H-8/c4","box":[904,1026,1057,1064],
 "ids":["quadrangle","stair.court-1"],
 "severity":"low","category":"readability","title":"The g of Quadrangle stands against the first line of the court stairs",
 "text":"The descender of the g in Quadrangle ends 1.8 px from stair.court-1 (y about 1062); N-06 asks for 3 px from every line. What right looks like: the label 2 to 4 px further north. There is room up to the street wall at y 1021. The stairs stay."},
{"role":"compose","cell":"H-11/c3","box":[1012,1380,1036,1427],
 "ids":["exit.zone_line:z6r0","wall-16"],
 "severity":"low","category":"design","title":"The Upper Jeuno arrow touches the exit hall's south wall",
 "text":"The arrow's tip is at y 1424 and wall-16, 3 px thick, runs at y 1426, so the two meet; the wings also lie on the fading dashed sides of the way at x 1016 and 1032. E-05 wants the head on no line. The game map's arrow stands free inside the box, with paper between its tip and the south wall. What right looks like: the same arrow about 8 px shorter or further north, its tip clear of wall-16."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open(os.path.join(os.path.dirname(p),'report.md'),'w').write("""# Review r0 of 243/0, Ru'Lude Gardens

The map is close to the game map and nearly ready. One high finding for the cartographer, three low ones for the cartographer and decorator, one low one for compose.

## Unsure of

- **Sunk embassy rooms, solid or dashed.** I ask for dashes where the plaza covers them (F-07, L-05), as the solid outlines close the way in from Upper Jeuno. R-04 says a lower room is solid and dashed only under an upper room; it does not name a room under a plaza. The editors may want to settle this. Earlier reviews let the solid outlines pass.
- **Height tone.** The plaza (0), the lower court (-9) and the hall's upper floor (5) have the same tone, as `mg tone` spreads its steps over 120 yalm. By H-01 a map with little height hardly changes colour, so I raised no finding. Here the levels cross each other, and set heights might make the court easier to read.
- **Upper Jeuno.** Its descenders cross the grid line y 1472. I accepted it: there is no room between the exit hall and that line, and the game map prints the name there.
- **Leaders.** They cross both outer rings, and more than the one line of N-11. I accepted that, as the game map does the same.
- **Pillars.** They stand where the texture has them, not where the game map does (M-03).
""")
