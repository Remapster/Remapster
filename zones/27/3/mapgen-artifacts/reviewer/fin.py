import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The two halves follow the data and the game map: walls join, all doors are open, the wells and hatches are filled, and every walked spot of each half can be reached. The sunken channels in the two hatch chambers look like solid wall and need the pit fill. The rest is two blemishes for compose."
d["new"]=[
{"role":"cartographer","cell":"G-7/c2","box":[876,864,929,929],"ids":["ledge-tf20e4","ledge-1","ledge-2","ledge-ta1a7f","ledge-3","ledge-4"],"severity":"medium","category":"readability",
"title":"The sunken channels read as solid wall",
"text":"The channel in the chamber and its two short outlets have wall lines and bare paper inside, the same look as the solid racks in the halls, so a player takes them for walls that stand up. They are 2 yalms deep: the height map has 22.0 there against 24.0 beside it, the 3D view shows a bare paved bottom without water, and walkable.geojson has no floor in them. The style guide counts a place inside the floor or against its wall, where the ground drops away and nobody walks at the bottom, as a pit (W-11, W-12). Right would be: ledge-tf20e4, ledge-1 and ledge-2 each as one closed line, closed along the chamber wall, with data-pit=\"1\", the floor left out inside as now; compose then fills them brown. Keep their shape and the floor between channel and outlets. Also in: I-9 (box 1119,1119 to 1172,1185), the mirrored ledge-ta1a7f, ledge-3 and ledge-4."},
{"role":"compose","cell":"K-6/d2","box":[1444,752,1475,784],"ids":["wall-t269bd","wall-tc3260","wall-t0e145","wall-tbb6c7"],"severity":"low","category":"design",
"title":"Open wall ends of the two east corridors are cut square",
"text":"The corridor beyond door _0rc ends open where the data ends, which is right, but its two walls stop at x 1472 at full width with a square end. W-10 asks for a taper over the last 28 px where a wall line ends in the open. In map.svg these lines are plain strokes with a butt end. Also in: L-6, J-10 and K-10, where the walls of the corridor beyond door _0rd stop at x 1344 (y 1267 and 1293)."},
{"role":"compose","cell":"L-8/c2","box":[1510,993,1562,1016],"ids":["floor-9","floor-1"],"severity":"low","category":"wrong",
"title":"Faint darker patch on flat floor at the chamber doors",
"text":"Inside the round chamber, below its north door, the floor has a soft darker patch: #f0d8a2 at (1536, 1000) against #f1daa4 at (1520, 1024). The height map is flat there at 24.0, so the tone should be even (H-01). It is hardly visible. Also in: D-8, at the north and the south door of the west chamber, (519, 1000) and (519, 1050)."}]
json.dump(d,open(p,"w"),indent=1)
open('out/report.md','w').write("""# Review r0 of map 27/3

All 26 cells were looked at. Three findings: one medium for the cartographer (the sunken channels look like solid wall), two low for compose.

## What I am unsure of

- **Channels, G-7 and I-9.** The data flags them as water at 22.0. The 3D view shows only a paved bottom, so I agree with the decorator that they get no water, and ask for the pit fill. W-12 speaks of open shafts and pits; that it covers a channel only 2 yalms deep is my reading. If the game shows water there, they should get water in place of the fill.
- **Corridors behind doors _0rc and _0rd, K-6 and K-10.** Nobody could tell whether these doors open. If they never do, F-03 asks for paler lines on the corridors behind them. I raised nothing.
- **Racks in the halls.** The game map leaves them out. They are 8 yalms high and people walk round them, so I let them stay.

## Tool lines that are no fault

- lint: the 20 gaps are doorways or corridor walls that end beside one, the 4 stubs are the jambs of doors _0rc and _0rd, and the 4 loose ends are the open corridor ends.
- doors: _0r0, _0r1, _0ra and _0rb have their openings in the chamber wall, about 4 px from the door. _ir6 is the lid of the stone slab.
- drops: the lines listed are furniture along the hall walls, not ledges.
- reach: the two islands are the two halves of the map, which have no way between them here.
""")
