import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"K-10":"coast bulge as on the game map, sea meets the line",
"K-11":"coast line thins out at its open end where the game map's sea ends",
"H-12":"covered way dashed on both sides, then the faint way past the exit; arrow starts at its end",
"H-8":"terraces and ramps right; the middle tower's arrow lies over its covered stairs. Its long leader is needed: the nearest free place for the label is about 190 px off",
"J-7":"pond at its place with its edge; the east tower's label box is 1 px off wall-tb05ad, but its letters stand well clear of the line",
"J-4":"wall-5 closes the ground nobody reaches, as the data has it, so the island is no fault; the way to Fei'Yin lies in a straight box of bare paper"})
d['summary']="The terraces, ramps, canyons and all ten exits agree with the data and the game map, and no wall closes a way. The six towers are drawn as rooms with their stairs, and the sea meets its coast. Three blemishes are left: a crowded arrow at the middle tower, a needless leader at the southwest tower, and a straight box of bare paper behind the gate of Fei'Yin."
d['new']=[
{"role":"decorator","cell":"H-8/b3","box":[1000,1040,1020,1066],"ids":["exit.zone_line:z33g"],"severity":"low","category":"readability","title":"The arrow of the middle tower covers its covered way","text":"The arrow's tail starts at about (1008,1060), inside the covered way, and both wings of its head lie on the dashed sides wall-12 and wall-13. The leader runs into the head as well, so stairs, arrow and leader read as one dark lump. The handoff psoxja-arrows gives the reason, a cliff 14 px north. E-05 asks that the arrow starts where the way ends, here (1008,1055), and that its head lies on no line. Right: the two dashed sides stay visible and the leader starts beside the arrow, for example at the east side of the way near (1014,1056). If no arrow fits between the way's end and the cliff, a smaller one like that of the east tower is enough. The label can stay where it is."},
{"role":"decorator","cell":"G-9/a4","box":[735,1196,866,1238],"ids":["exit.zone_line:z33e"],"severity":"low","category":"design","title":"The southwest tower's leader is a second line beside its arrow and runs along the cliff","text":"From (863,1200) both an arrow and a leader leave. The leader meets wall-t502a7 at a flat angle, svgq.py leaders measures 17 px along it, and then crosses both canyon walls, wall-t502a7 again and wall-t3b565, at about (755,1233). N-11 allows one line besides its own building and none along a line. The arrow already points west and its tip at about (791,1200) is some 60 px from the label, which is near enough for an exit (N-10, 80 px). Right: leave the leader out, or, if it stays, start it so that it crosses the cliff squarely and does not leave from the arrow's tail. Also in: F-9, F-10."},
{"role":"cartographer","cell":"J-4/b3","box":[1234,526,1263,586],"ids":["floor-9"],"severity":"low","category":"design","title":"A straight box of bare paper shows round the way to Fei'Yin","text":"The floor behind the gate has a rectangular cut from (1234,526) to (1263,586), wider than the way itself (1240 to 1257). Its hard straight edges show as a pale box in the natural ground, and F-01 asks that no straight shape shows there. The handoff feiyin-unreached explains the strip: the way should fade out by itself. Right: the ground reaches the two sides of the corridor, wall-tc509c and wall-tb7650, so that only the way itself is pale. The way past the exit keeps its place and its open end."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 111/0

The map is right in what a player needs: every exit can be reached, the ramps between the terraces are open, and cliffs, coast and ponds agree with the data and the game map. Three findings, all low.

## What I am unsure of

- **Arrow of the middle tower.** The cliff leaves about 12 px north of the stairway, so no arrow there will be quite free. The finding asks for less crowding, not for a perfect arrow.
- **Leaders of the middle and east towers.** Both cross one line more than the style guide allows. I raised neither: I searched for free places and found none within about 190 px and 115 px of the stairways.
- **High ground nobody reaches.** The game map outlines it at several places, and also the slope at the coast near (1360,890). The map leaves it out, as the brief says. The editors may want some of it back.
- **The towers.** The game map draws each as a small white tower. This map draws the room people enter, with its buttresses. I take that as right, since the floor inside is walked on.
- **The ponds.** The three pits are filled as ponds, after the game map. The texture shows a dry, dark bottom.
""")
