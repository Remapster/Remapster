import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "out"
D, R, S = "decorator", "reviewer", "surveyor"
H = []
def add(id, for_, text, box, **k): H.append({"id": id, "for": for_, "text": text, "applies_to": {"box": box}, **k})
add("great-hall-slab-tops", [D, R], "The four small light pieces at the south end of the great hall are tops of broken slabs, about 3 to 7 yalm over the sand. People can only drop off them; they are drawn as floor with a ledge.", [1136, 860, 1300, 916], meant=True)
add("square-hall-slab-tops", [D, R], "As in the great hall: four tops of broken slabs at the south end of the square hall, floor with a ledge round each.", [624, 1244, 788, 1300], meant=True)
add("broken-floor-way-down", [D, R], "The ledge along the broken floor is open in the middle on purpose. The slabs tilt down to the sand there, steep but without a sheer drop in the height map, and it is the only way between the hall and its two tunnels. The same gap is in the square hall at about (694 to 721, 1248 to 1262).", [1190, 858, 1234, 886])
add("great-hall-pillars", [D, R], "Two solid brick pillars, 36 by 36 px (the brief's text says 9 by 36; the pictures and the 3D view show 36 square). No floor inside. The game map does not draw them.", [1196, 678, 1236, 833])
add("boulders", [D, R], "The small closed outlines in the great cave and the two eastern chambers are boulders, no holes. Drawn: free-standing ones of about 9 square yalms or more, over 1 yalm high. Those that lean on a wall are part of the wall line, as bumps. Smaller or lower ones are left out. The game map draws none.", [884, 1130, 1166, 1300])
add("exits-end-early", [D, R], "The floor ends a short way past each zone line, near where the game map ends the two desert corridors. The data goes on round a corner at all three exits; that part lies behind the zone line and is left out, so three traced lines there (wall-t14b51, wall-t27cac, wall-t38bea) are not used.", [320, 370, 1600, 1010])
add("ways-not-on-game-map", [D, R], "Drawn from the data, not on the game map: the tunnel to Cloister of Tremors, the passage to 208/2 south of the square hall, and the dead end south of the south hall.", [320, 874, 1172, 1822])
add("passage-end-guessed", [R], "The floor past the passage to 208/2 (below y 1344) goes straight on in the tunnel's direction. Its shape there is not measured; compare it with map 208/2.", [744, 1340, 796, 1384])
add("corridor-caps", [D, R], "The rounded ends of four corridors are fallen in: sand and rock, so natural ground and an uneven line at the end of a built corridor.", [534, 752, 1168, 1334])
add("egg-racks", [D], "The middle chamber on the east side holds six rows of posts with eggs in slings between them, two running east to west and four north to south. No walls are drawn for them; they may serve as a landmark.", [1262, 1500, 1306, 1562])
(root / "handoff.json").write_text(json.dumps(H, indent=1) + "\n")
(root / "report.md").write_text("""# Quicksand Caves, map 208/1, round r1

## This round

- F001, fixed: the broken slab in the south-west corner of the great hall and of the square hall now has its ledge (ledge-7, ledge-8) and laid floor (floor-27, floor-28). The ledge joins that of the next slab, since the notch of rubble between them is under 2 yalms wide. The way from the tunnel into each hall stays open.

## The map

There are no remarks. The whole map is drawn: the halls and corridors with built walls, the tunnels, the cave and the chambers with natural ones.

## Moved or left out on purpose

- Built walls run straight along the inner wall face. The cornices, cracks and rubble along them are left out.
- The south ends of the great hall and the square hall have caved in. The edges of the slabs are ledges, open in the middle where the slabs tilt down to the sand.
- The two pillars of the great hall are solid and 36 px square; the surveyor's note says 9 by 36.
- Free-standing boulders of about 9 square yalms or more are drawn. Those against a wall are bumps in the wall line; smaller or lower ones are left out.
- The corridors at the three exits stop a short way past the zone lines. The corners behind them are left out.
- Drawn although the game map leaves them out: the tunnel to Cloister of Tremors, the passage to 208/2 and the dead end south of the south hall.
- The egg racks in the eastern middle chamber are left to the decorator.
- The heights of the floor colours are the automatic ones.

## Unsure

- The way down over the broken slabs: the slope is steep, about as steep as people can walk. I judged it from the heights and the 3D view, not from play.
- The floor past the passage to 208/2 is not measured, only continued.
- Whether the boulders help the player or are too much detail: the game map draws none.
- Whether people drop in through the shaft over the south dead end; the data does not say.
""")
(root / "replies.json").write_text(json.dumps([{"id": "F001", "reply": "fixed", "text": "Right, the heights show it in both halls. Each corner slab now has a ledge along its north edge and laid floor behind it, the same shape in both. Unlike your sketch, the ledge does not turn down to the south wall at x 1160 but joins the ledge of the next slab at (1166, 903), and at (654, 1287) in the square hall: the rubble between the two slabs rises too, and a notch there would be under 2 yalms wide (W-07). The way north of the slab stays open.", "changed": ["ledge-7", "ledge-8", "floor-27", "floor-28", "floor-11", "floor-17", "ledge-t920e5", "ledge-t9f824"]}], indent=1) + "\n")
