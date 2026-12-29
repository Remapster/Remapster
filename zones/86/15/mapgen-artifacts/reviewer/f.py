import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['H-10']="The southern dead end is closed all round and has the shape of the game map; the burrows are rightly left out."
d['summary']="The cave is complete and easy to follow: all four passages are open, walls join, stair lines and boulder ledges lie on what the ground shows. One thing is wrong: the three side caves are drawn as dry pits, while the data and the game map have water there."
d['new']=[
{"role":"cartographer","cell":"J-7/b2","box":[1219,833,1280,895],"ids":["wall-1","wall-2","wall-3","floor-1"],"severity":"medium","category":"wrong",
"title":"The three side caves are marked as pits but are ponds",
"text":"wall-1, wall-2 and wall-3 carry data-pit, so they are filled brown as dry shafts. They read as water: the data flags water in all three, the game map colours exactly these three spots green and leaves the wall open there, and in the 3D view leaves of water plants lie flat in the air over the drop, level with the brim, as on a surface that the view does not show. The walkable floor also stops at the edge of the shallow hollow in each mouth, not at the line drawn now. W-11: with water in it, it is water. Right: take data-pit off the three; keep their outer line as the rock wall; take away the wall line across each mouth, so that the wall is open there as on the game map; and end floor-1 at the shore, the edge of the hollow. The shore runs about (1220, 872), (1222, 885), (1232, 893), (1241, 888) for wall-1; (1049, 1093), (1036, 1093), (1027, 1103), (1030, 1111) for wall-2; (950, 931), (952, 941), (948, 947), (941, 951), (933, 948) for wall-3. Draw no wall along that shore: its thin edge comes with the water, from the decorator. The hollows elsewhere stay plain floor, as the game map has no water there. Also in: H-9, G-7."},
{"role":"decorator","cell":"J-7/b2","box":[1219,833,1280,895],"ids":["wall-1","wall-2","wall-3"],"severity":"medium","category":"missing",
"title":"The water of the three side caves is not drawn",
"text":"This answers the handoff pits-or-water: ponds. The game map shows a green patch at each of the three side caves, the data flags water there, and the leaves of water plants hang level with the brim. Right: one pond (rm-f-pond) in each, filling the side cave up to its rock wall and the shallow hollow in its mouth out to the shore, with the thin water edge (rm-s-water_edge) along the shore where it meets the floor (S-01, S-03, S-04). Boxes: (1219, 833) to (1280, 895), (1026, 1091) to (1087, 1151) and (927, 926) to (952, 952). It needs the pit marks gone first; the cartographer has a finding for that. The rock pillars can stay left out. Draw no water in the other hollows. Also in: H-9, G-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 86/15

The cave matches the data and the game map. All four passages are open and every spot can be reached.

Two findings, both medium, on one matter: the three side caves are drawn as pits and should be ponds.

## Unsure

- The water surface itself does not show in the 3D view, and the ground falls 6 to 10 yalm there. That it is water rests on the data's water flag, the green patches of the game map, water plants that lie level with the brim, and the walkable floor, which stops at the edge of the hollow. A look in the game would settle it.
- The data flags water in the shallow hollows elsewhere in the cave too. They stay plain floor because the game map shows floor there, and some of them lie across a tunnel people walk.

## Looked at and fine

- lint: the four loose ends are the boulder's ledges, open where sand ramps lead up.
- drops: the listed ones are rock steps on the slopes (shown by stair lines), the rough foot of the walls, and burrows outside the walls. The tallest, 3 yalm at (946, 1143), is such a burrow.
- No labels: the game map prints only its title, and there are no exits to other zones.
""")
