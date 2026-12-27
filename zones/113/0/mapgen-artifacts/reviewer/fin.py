import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has the shape of the game map, and adds the north-west field, the tunnels and the ledges it leaves out; coast, cliffs, landmarks and names are right. One drop that shuts the way west of the northern hill has no one-way arrow. The rest is small: two rocks, the fit of the other red arrow, and two points for compose."
d['new']=[
{"role":"decorator","cell":"H-7/a3","box":[948,884,1020,925],"ids":["ledge-2"],"severity":"medium","category":"missing","title":"No one-way arrow at ledge-2",
"text":"ledge-2 runs from the west cliff to the hill and shuts the whole way between them, so the map reads as closed there. It is a drop of about 3 to 5 yalm, from the north side (about 5 to 8 yalm high) to the south side (about 1 to 3). At 11 places I measured along it, its steepest px is 55 to 66 degrees. The cartographer gives 55 to 57 degrees at the gentlest for ledge-4, which has an arrow. So people can jump down here to the south and must walk back round the hill. E-09 asks for a red arrow across the edge: one rm-one-way pointing south, tail on the north side, head on the low ground. About (966, 916) has room, between the rock wall-10 and the hill and west of the rock wall-12; keep head and tail clear of those lines. As at ledge-4, the walkable data counts the step as connected, so nobody has confirmed it in the game."},
{"role":"decorator","cell":"I-6/b3","box":[1112,752,1132,776],"ids":["one-way.north-ledge"],"severity":"low","category":"readability","title":"Head of the north arrow touches the cliff",
"text":"The east wing of the head of one-way.north-ledge lies on the cliff line at about (1128, 773), and its tip stands right under the rock wall-15. E-09 wants room around the head. Make this arrow a little smaller, or move it a few px west and south, so that the head stands clear between the two cliffs and still lies north of ledge-4."},
{"role":"compose","cell":"I-6/b3","box":[1108,748,1134,824],"ids":["one-way.north-ledge","ledge-4"],"severity":"low","category":"readability","title":"The arrow's light border pales the ledge and the cliffs",
"text":"The soft border round one-way.north-ledge lies over the lines: ledge-4 and the cliffs on both sides are washed out to a pale brown there, so the drop the arrow explains is the faintest line in the passage. The border should take from the floor only and leave the lines at full strength, as L-06 has it for the halo of symbols."},
{"role":"compose","cell":"J-9/a4","box":[1200,1160,1226,1176],"ids":["exit.zone_line:z352"],"severity":"medium","category":"missing","title":"The beach tunnel's exit has no arrow",
"text":"The tunnel from the beach leads to the Valley of Sorrows, but it fades out at about (1216, 1168) with no arrow, and the name stands over 200 px north of it. Both exits share one label, as E-05 asks, but its picture shows an arrow from the end of each road. The decorator reports that a label holds one arrow only. Let a shared exit label have a second arrow, here from the end of the beach tunnel."},
{"role":"cartographer","cell":"G-9/a4","box":[854,1186,866,1198],"ids":["wall-20","wall-19"],"severity":"low","category":"correctness","title":"Two small rocks are square on two sides and off their place",
"text":"wall-20 has a straight right side and a flat foot that meet in a square corner. The texture shows a round rock, about (855, 1187) to (861, 1196), some 3 px farther west. wall-19 is the same: the rock is an oval, about (1174, 1012) to (1181, 1021), and the outline lies some 2 px too far east. Draw both as small rounded outlines at the rocks. Also in: I-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of Cape Teriggan (113/0)

The map is close to finished. One finding sends it back: the one-way arrow at ledge-2.

What I am unsure of:

- Are ledge-2 (west of the northern hill) and ledge-4 (the northern passage) one way in the game? I measured ledge-2 at 55 degrees or steeper, and the cartographer gives the same for ledge-4, but the walkable data counts them as connected. If people can walk up ledge-4, the way to Gustav Tunnel is open both ways and its arrow is wrong. Somebody who knows the zone should say.
- The two steps at the east passage (ledge-5, ledge-6) are drawn with open ends. The height map has a gentler place beside ledge-5 (about 45 degrees); at ledge-6 it is less clear.
- The coast beyond the data is taken from the game map by eye. It fits the game map in the pictures.
- Twilight Beach stands on the land beside the beach, because the beach is too narrow for it. The game map prints it partly there too.

The drops check lists 2393 places with no line. I did not go through them one by one. The tallest ones it names are cliff faces, hilltops and tile edges outside the field, which are left out on purpose, and I saw no drop without a line on the drawn floor.
""")
