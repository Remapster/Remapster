import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound: every way, door, stair and drop matches the data, and it reads as the game map with the missing parts added. No fault needs a role to go back at once. What is left are one exit without an arrow, which the label format cannot give, and small blemishes in the shading and in the garden."
d['coverage'].update({
"G-10":"kitchen, tables and door right; the gap to the north recess is a hidden door: 3D shows a loose panel of that width in the wall, so the opening is right (R-07)",
"I-7":"long hall and door right; a faint darker patch on its flat floor before the door, raised for compose",
"E-7":"altar room, drop line and side steps right (the free ends of ledge-t617cc are at the steps); the arrow's border pales the lines, raised for compose",
"K-7":"stairs, bend and cave match the data; its arrow starts just past the faded end, fine; pale strip in the cave raised for compose",
"E-8":"round room, apse platform with its edge (free ends at the side steps) and both doors right, clean"})
d['new']=[
{"role":"compose","cell":"J-7/d3","box":[1295,848,1336,912],"ids":["floor-29","exit.zone_line:z4fc"],"severity":"medium","category":"missing","title":"The western of the two eastern cave exits has no arrow",
 "text":"The cave end at about (1328, 903) leads to Den of Rancor (exit z4fg), but nothing marks it: it fades out with no arrow, and a player takes it for an unfinished cave. The exit z4fc, 93 px away, has the arrow and the name. E-05 lets both share the label, and its sheet shows one arrow from each road to the one name. The decorator reports that a label holds only one arrow. Right would be a second arrow from the end of floor-29 towards the shared label exit.zone_line:z4fc."},
{"role":"compose","cell":"E-7/c1","box":[622,800,658,860],"ids":["one-way-altar","one-way-north","one-way-south-west","ledge-tf9b12","ledge-t617cc","ledge-t4a581","ledge-1"],"severity":"low","category":"readability","title":"The light border of the one-way arrows washes out the drop lines",
 "text":"The light border of the red arrows lies over the walls and ledges and pales them, so the drop line is weakest just where the arrow crosses it. In the altar room both side walls of the narrow way (x 633 and 647) and the drop at y 845 turn pale too. E-09 asks for a soft light border, but round a symbol no line should be taken away (L-06). Right: the border lightens the floor only, the lines keep their full colour. Also in: J-6, F-9."},
{"role":"compose","cell":"E-10/b3","box":[614,1295,652,1322],"ids":["floor-24","floor-3","floor-15","floor-29"],"severity":"low","category":"design","title":"A pale strip along the inner cave walls",
 "text":"In the short pieces past the cave exits the ground is paler than the rest along the inner wall, about 6 px wide and with a visible start where the piece meets the cave's own floor. Natural ground should be darkest at its wall (F-01), and go on without a seam (E-02). The outer walls are right. Also in: E-6, J-7, K-7."},
{"role":"compose","cell":"I-7/c3","box":[1158,886,1178,928],"ids":["wall-14"],"severity":"low","category":"wrong","title":"A faint dark patch on the flat floor of the long hall",
 "text":"West of the door _mfb a soft oval shadow lies on the hall's floor, round about (1170, 907), beside the short door jamb wall-14. The floor is flat there on both sides (height map 0), so there is no drop to cast it, and no other door jamb has one. Right: an even tone (H-01, H-06)."},
{"role":"cartographer","cell":"G-8/b2","box":[838,970,922,1078],"ids":["wall-t61e1f","floor-16"],"severity":"low","category":"correctness","title":"Garden: outer wall and shore a little off",
 "text":"Along the pond the outer wall wall-t61e1f runs up to 7 px (2 yalms) inside the real one: the texture has the water reach y 973 in the north and y 1075 in the south between x 870 and 921, with a straight slanted side to about (843, 1000), and only the floor east of x 921 is bounded at y 979 and 1069. The shore of the drawn floor also has a bump at (886, 996), which is a tree root over the water: the island's edge there is a smooth curve ending in a straight run at y 998. If the shore changes, the decorator's pond-garden and pond-garden-edge must follow."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 159/2, Temple of Uggalepih

The map is good to use. All 35 cells were looked at. Five findings: one medium and three low for compose, one low for the cartographer.

What I am unsure of:

- **Exit z4fg without an arrow.** E-05 shows two arrows to one shared name; the decorator says a label can hold only one. I gave it to compose. If the editors are content with one arrow, it can be accepted.
- **Upper west passage to map 159/4 (I-10).** It lies exactly over the lower corridor, so the map cannot show that there are two ways. The style guide forbids naming the other map (E-04), so I raised nothing. The editors may want a sign for it.
- **Dashed line across the east gallery (J-10).** It is the hall's wall below and follows F-07, but a player may take it for a barrier.
- **Garden floor (G-8).** It is moss and earth with broken tiles. It is drawn as laid floor. I left that, as tiles and moss are mixed.
- **Kitchen recess (G-10).** The game map does not show it. The 3D view has a loose panel in the wall as wide as the drawn gap, so I take it for a hidden door. The brief lists no door there.
- **Tool output.** Lint, doors and drops list spots at door jambs, stair feet, pillars and the pond's shore. I found none of them to be a fault.
""")
