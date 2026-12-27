import json
new=[{"role":"decorator","cell":"G-7/d1","box":[930,798,962,898],"ids":["lift.west","lift.east"],"severity":"low","category":"design",
"title":"The leaders of both Elevator labels stop beside the word, not at it",
"text":"The leader of lift.west ends at (938, 831), about 8 px right of the word's box (842 to 930, 798 to 826) and 5 px below it, right by the horizontal grid line at y 832. So the line hangs in the paper and does not lead to the word. lift.east is the mirror image: its leader ends at (1110, 831), 8 px left of its word. Right is a leader whose upper end points at the word itself, as in the example of N-11: for instance the label a little nearer to the lift's side, so that the line comes up under its last (west) or first (east) letters. Keep the word between the grid lines (N-05) and the dot in the middle of the platform. Also in: I-7."}]
d={"format":"remapster-review-delta/1",
"summary":"Two mirrored lift halls with side rooms and south corridors, all on one floor, and brought to the style guide of today: straight built walls, laid floor in one tone, doors at their true width, four filled holes without arrows, and plain lift platforms named Elevator. Walls, floor and openings match the heights, the texture and the 3D views. One blemish: the leaders of the two labels stop beside the word.",
"remarks":{},
"coverage":{
"F-7":"the room, its neck and the door at x 838 match the data; the hole is filled up to its line, no arrow, and has the size of the real opening",
"G-7":"both rooms, the necks and the three doors are open at their true width; the narrow point between passage and corridor is in the data too; hole filled; the two gaps lint names are the doors, 12 px wide between the line ends; the west leader stops beside its word (raised)",
"H-7":"round hall walls closed, the two halls apart as in the data and the game map; platform plain, its edge a drop when the lift is away; 3D shows no ring of open shaft wide enough for a pit fill",
"I-7":"mirror of G-7: rooms, necks and doors right, hole filled, platform plain; the leader crosses only the platform's own edge and the hall's wall, which N-11 allows, but stops beside its word (raised at G-7)",
"J-7":"the room, its neck and the hole match the data; outer walls closed",
"G-8":"corridor straight, half pillars left out as small bumps; the loose ends at y 1030 are the door frame, open; plain floor under the ceiling hatch",
"I-8":"mirror of G-8: corridor, door and room match the data; the loose ends at y 1030 are the door frame"},
"new":new,"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1,ensure_ascii=False)
open("out/report.md","w").write("""# Review 0 of this run, map 9/13

One finding, low: the leaders of the two Elevator labels stop beside the word. The map has what the ticket asks for: walls, floor, holes and labels follow the style guide of today. The map has no exits to other zones.

What I am unsure of:

- **Lift platforms**: W-12 names the open shaft round the lift in Pso'Xja as a pit. The data of this map has no platform, only the open shaft, about 8.8 yalms wide. The cartographer gives the platform as 8 yalms wide, which leaves a strip of about 1 px, too thin for a fill. I took that width from the brief and did not see the platform itself in 3D.
- **The platform's edge** has the full strength of a wall, so a player could read it as a closed ring. I did not raise it: when the lift is away it is a drop, and a drop has a line (W-05).
- **Holes**: inside its line each one shows only about 5 px of fill, so at normal size it reads as a small dark square. Its size is the true one, and the rules ask for no more.
- **Leaders**: `svgq.py leaders` flags both for crossing two lines. I read N-11 as allowing it: the platform's own edge, and one line more.
- **Floor ways in the brief** at outer walls: I did not look at them in 3D again. The last review looked at seven of these walls and found them solid; the data shows no floor past them.
""")
