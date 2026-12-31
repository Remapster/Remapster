import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Two mirrored halls, joined by an archway, each with a ramp, a gate, a corridor and a round platform over a shaft. Walls, drops, openings and pits fit the height and texture maps, and every way can be followed. Only one blemish is left: the open ends of the ramp sides and rails are cut off square."
d['new']=[{"role":"compose","cell":"G-7/a3","box":[828,908,900,944],"ids":["ledge-1","ledge-2","ledge-3","ledge-4","ledge-9","ledge-10","ledge-19","ledge-20"],"severity":"low","category":"design","title":"Open ends of the ramp sides and rails are cut off square",
"text":"The north ends of ledge-1 and ledge-2 (y 914) stop in the open floor at full width with a square end. W-10 asks for a point over the last 28 px where a line ends in the open. The height map shows the ramp side sinking to nothing there, so no door or built opening calls for full width. Right: these ends narrow to a point, the south ends stay as they are. Also in: I-7 (ledge-3, ledge-4), G-9 (ledge-9, ledge-10, y 1140) and I-9 (ledge-19, ledge-20, y 1140)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 37/103 (Temenos)

One low finding, for compose: eight open line ends are cut off square (W-10). Nothing for the surveyor, cartographer or decorator.

## Routes

- West platform to the west hall: G-10, G-9, G-8, G-7. Bridge, corridor, gate and ramp read as one open way. The dashed line under the bridge is the shaft's edge; cleared up with the height map.
- West hall to the east hall: G-7, H-7, I-7. The archway is open, 24 px between its pillars.
- East hall to the east platform: I-7, I-8, I-9, I-10. As in the west; the gate is open.
- West hall to its north and west arms: G-6, F-7. Both end at closed gates, drawn as walls; the data has no exit or door there.
- East hall to its north and east arms: I-6, J-7. The same.
- Hall floor beside the ramps: F-8, G-8, I-8, J-8. The ramp sides read as drops, and people walk round to the ramp's foot in the same hall, so no red arrow (E-09).

There is no game map to compare with.

## Unsure

- **Pit or hole:** both shafts are drawn as pits (W-12). In 3D the east one opens onto another lift room below. The data has no rail or unseen wall at the shaft edge, and lists no drop there either. If people can fall in and walk on below, the east one should be a hole (W-11). Only a try in the game settles it.
- **Lift or teleporter:** the platforms have no name. The data calls the west one a teleporter and the east one a place of arrival, and neither gets a name (N-02). If they are lifts, both need the label Elevator (E-10).
- **Feet round the shafts:** the walker's data is patchy there: some parts of the four outer feet count as reached, others not. I found no way onto them, so the pale lines are right as far as I can tell.
""")
