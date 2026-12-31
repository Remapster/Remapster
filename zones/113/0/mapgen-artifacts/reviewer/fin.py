import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has the shape, names and landmarks of the game map, and the beach tunnel now has its brown arrow. One thing misleads: the two rock steps at the east passage are drawn with open east ends, but the rock runs on to the cliff there. They need their full lines and red arrows. Three small rocks still stand about 3 px off."
d['remarks']={"decorator:valley-arrow-beach-tunnel":"followed"}
d['coverage'].update({
 "I-7":"ledge-3 tapers from the cliff; ledge-5 stops short of the east cliff (new finding); wall-17 about 3 px off its rock (F006)",
 "H-8":"hills closed with bare paper; ledge-6 stops short of the east cliff (new finding); wall-18 about 3 px off its rock (F006)",
 "H-7":"hills closed, ledge-2 joins hill and cliff with its red arrow; ledge-5 begins here and has no arrow (new finding)",
 "I-8":"east field clean, wall-16 and wall-19 clear of the cliffs; ledge-6 ends open at the cell's west edge (new finding)"})
d['new']=[
{"role":"cartographer","cell":"H-8/d1","box":[1077,940,1102,984],"ids":["ledge-5","ledge-6"],"severity":"medium","category":"wrong",
 "title":"ledge-5 and ledge-6 have openings that are not there",
 "text":"Both ledges stop in the open, ledge-5 at (1091, 945) and ledge-6 at (1090, 977), with about 6 px of plain floor to the east cliff, so the map shows a way round them. The texture and the 3D view (from (1090, 958) to the north, from (1086, 996) to the north) show both rock faces running on to that cliff. ledge-5: the height map falls from 1.0 to -0.6 yalm at x 1092, 1.6 to 0.0 at x 1096 and 2.2 to 0.3 at x 1097, with a sharp edge each time. ledge-6: 1.5 to -1.2 at x 1092 and 1.5 to -0.9 at x 1094; right at the cliff, x 1096 to 1097, the step is lower (about 0.5 to 1 yalm), but it is rock too and no smooth slope. stops.geojson has a drop along both, from (1081, 945) to (1097, 944) and from (1072, 973) to (1097, 981). W-05 allows a gap only where a smooth slope leads from top to foot; the handoff east-passage-ledges calls these openings a choice, not measured. Run ledge-5 on along about y 944 to the east cliff at about x 1098, and ledge-6 on by about (1094, 978) to the cliff at about (1098, 980), each ending on the cliff's line. If reach then calls a part cut off, say in the handoff that the ledges are meant. Also in: H-7, I-7, I-8."},
{"role":"decorator","cell":"H-8/d1","box":[1077,925,1102,1000],"ids":["ledge-5","ledge-6"],"severity":"medium","category":"missing",
 "title":"No one-way arrows at ledge-5 and ledge-6",
 "text":"Both rock steps cross the whole way at the east passage: a rock face of about 2 to 4 yalm, high side north, low side south. stops.geojson lists both as drops with down_to S. ledge-2 and ledge-4 are drops of the same kind and have their red arrow; without one here the reader takes the steps for a closed way once the lines reach the cliff. E-09: one rm-one-way pointing south across each, at about (1086, 944) and (1092, 977). The ledges are only about 32 px apart, so the arrows must be small, about 0.3 to 0.35 of the stencil's size, and side by side so that the head of the first and the tail of the second keep apart; keep both clear of the cliffs. Nobody has tried the drops in the game: say so in the handoff. Also in: H-7, I-7, I-8."}]
d['changes']=[
{"id":"F003","status":"fixed","why":"The arrow's light border is now narrow and bright. ledge-4 and ledge-2 are dark right up to it and fade only where the arrow crosses them, as E-09 has it; the cliffs beside it keep their strength."},
{"id":"F004","status":"fixed","why":"A brown arrow starts at about (1252, 1200), where the beach tunnel ends, and runs east as the tunnel does; the name stands once, at the north tunnel. Its shaft crosses the coast line wall-38, its head lies clear on the sea. No name or line touches the head."},
{"id":"F006","status":"open","why":"Still so, the cartographer has not run since. At zoom 16 the outlines of wall-18, wall-3 and wall-17 lie about 2 to 3 px west of their rocks in the texture."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of Cape Teriggan (113/0), regeneration ticket

The remark valley-arrow-beach-tunnel is followed: the beach tunnel has its own brown arrow, and the name stands once. F003 and F004 are fixed. F006 (three small rocks, low) stays open. Two new medium findings send the map back: the rock steps at the east passage (ledge-5, ledge-6) are drawn with openings that are not there, and they lack red arrows.

## Routes

- Cloister of Gales to the main field, by F-5, G-5, G-6, F-6, F-7, G-7: clear; both tunnels read as covered ways. The dead-end tunnel in G-5 is closed at its end.
- Main field north to Gustav Tunnel, by I-7, I-6, I-5, J-5: clear; the red arrow says that ledge-4 is one way.
- Main field south, west of the hills, to the Outpost, by G-7, H-7, H-8, G-8: clear; the red arrow at ledge-2 shows the drop.
- Main field south, east of the hills, by I-7, H-8: raised. The map shows a way round ledge-5 and ledge-6, but rock runs from cliff to cliff.
- East passage to the Valley of Sorrows, by I-8, J-8, K-8: clear, arrow and name at the end.
- Outpost to Kuftal Tunnel, by G-8, G-9, G-10, F-10: clear.
- Outpost to Twilight Beach and its tunnel to the Valley of Sorrows, by G-8, H-8, H-9, I-9, J-9: clear; the new arrow shows the exit.

## What I am unsure of

- Are ledge-2, ledge-4, ledge-5 and ledge-6 one way in the game? If all are, nobody gets from the south of the map to the north on foot. The simulated walker finds a way back up at all but ledge-4, and I did not find where. The likeliest place I measured is the east end of ledge-6, where the step is only about 0.5 to 1 yalm; at ledge-5 I found none. Somebody who knows the zone should try them.
- My last review let the openings at ledge-5 and ledge-6 pass on the cartographer's word. The rule on gaps in W-05 (2026-12-29) and the finer heights and 3D views are why I raise them now.
- The beach tunnel's arrow crosses the coast and its head lies on the sea. It does what the remark asks, but it may look as if the way led into the water. An editor should say whether that is fine.
- The coast beyond the data is taken from the game map by eye.
- The drops check lists 119 places beside walked floor with no line. I read the tallest 40, not all: by their positions they are cliff faces, hilltops, tile edges and the ground over the tunnels.
''')
