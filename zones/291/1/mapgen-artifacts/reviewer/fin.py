import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The bamboo walls of remark cartographer:bamboo-walls are all there and close the floor to the path and its clearings, with the ways the remark names left open. The wood is bamboo and fills the land behind the walls, and the exit to Reisenjima Sanctorium has its name and arrow. The mouth of that exit is drawn almost shut, and a few bamboo leaves reach over the walls."
d['remarks']={"cartographer:bamboo-walls":"followed","decorator:sanctorium-exit":"followed","decorator:bamboo-between-paths":"followed, but for the leaf tips of three large bamboos over the walls, raised as a finding"}
d['new']=[
{"role":"cartographer","cell":"K-9/b1","box":[1384,1096,1399,1110],"ids":["wall-tf1bd8","wall-t5f31f"],"severity":"medium","category":"readability","title":"The mouth of the exit to Reisenjima Sanctorium is drawn almost shut",
"text":"The cleft behind the shrine gate is the map's only exit, but its two wall lines run together to a V: at y 1107 only about 2 px stay free between them, from about x 1391 to 1393. At normal size the cleft looks closed, and the exit's arrow seems to start behind a wall. The heights and the texture show the floor of the cleft about 11 px wide at y 1100 (x 1385 to 1396) and still 6 px wide at the door, y 1106 (x 1389 to 1395). Right: the lines stand on the rock beside that floor, so that the opening shows at least the real 6 px free at y 1107, for example with wall-tf1bd8 ending at about x 1387 and wall-t5f31f at about x 1397, both still 3 px wide there (W-10). Remark bamboo-walls asks to keep the rock at the shrine as it is: change only the last 10 to 12 px at the mouth. The arrow, the label and the torii can stay."},
{"role":"decorator","cell":"G-6/b1","box":[850,714,861,735],"ids":["bamboo-3","bamboo-7","bamboo-11","bamboo-4","bamboo-17"],"severity":"low","category":"design","title":"Leaves of three large bamboos reach over the walls onto the way",
"text":"The leaf of bamboo-3 crosses wall-72 at about (853,720) and ends 6 px inside the way north, at (860,726). That way is only about 14 px wide there, and the leaf has the colour of the walls, so it looks like a spur of the wall. The same with bamboo-7, whose leaf reaches into the big clearing at (866,895), and bamboo-11, whose leaf lies on wall-72 at (928,992). Rule L-07 and remark bamboo-between-paths want large bamboos clear of paths and walls. The stencil draws past its own box (overflow is visible), so a check of x, y, width and height does not show it. Right: these three stand far enough from the wall that the whole drawing, leaves too, stays on the land behind it, about 10 px farther west; bamboo-4, whose leaf touches the west side of its thicket at (804,780), a few px east; and bamboo-17, whose leaf hangs over the shore line into the river at (1326,960), a few px west. Also in: G-7, G-8, F-6, J-8."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 291/1 (Reisenjima)

All 36 cells looked at. Two findings: one medium (the mouth of the only exit is drawn almost shut), one low (bamboo leaves over the walls). The three changed remarks are followed.

## Routes

- Exit to Reisenjima Sanctorium to the bridge in J-6, by K-9, K-8, K-7, J-7, J-6: open all the way; raised the mouth of the exit.
- Bridge in J-6 to the glade in J-7, by the path and by the river bed: both open. The light shore lines show the river bed way only faintly.
- Bridge in J-6 to the ruin's meadow, by J-5, I-5, H-5, H-6, G-7: open; the nook at (1055,645) and the bay at (1015,750) are dead ends with a plain wall.
- Ruin's meadow to the big clearing, by G-7: down over the retaining wall by the red arrow, or round its south end; both are clear.
- Big clearing to the western clearing (F-6) and north to the river (G-6, G-5, F-5): open; raised the leaf in the way north.
- Ruin's meadow to the bridge in F-8 and on to the bridge in E-10, by G-8, F-8, F-9, E-9: open.
- Bridge in E-10 to the broken bridge in F-12, by E-11, F-11: open on both sides of the thicket; ends at the broken bridge, with the south dome behind it.

## Unsure

- The drop from the small strip in F-10, about (720,1234), into the river bed: stops.geojson finds no way back up, but the shore there is a light line, as if people waded. The decorator left the red arrow out because the river is 11 px wide. I accepted that; an arrow at 0.3 of its size might fit. Only the game can tell.
- Whether people can wade to the floor north of the river in F-5 and to the south bank in F-12. stops.geojson has unseen walls along part of the bank in F-5. Remark bamboo-walls asks to keep the shore lines, so I raised nothing.
- The severity of the exit's mouth: its arrow and name do say that it is an exit. I called it medium as the lines read as closed at normal size.
- From the last run, still so: river ends stop at a straight edge, and the domes are a paper ring with a brown shape where the game map has a soft dark blot. The small blot at (1054,807) follows the game map alone.

## Tools

- reach: only places that handoffs explain.
- doors: _831 and _832 lie in the water.
- lint: 29 loose ends. They are river ends, the ruin's walls, the retaining walls and the rock at the shrine, all of which end in the open.
- drops: the tallest are the torii, the gate and boulders. I did not look at the 42 small ones that the tool leaves out of its list.
- decor-check: the footpath's soft edge touches the walls in the narrow ways; it reads well.
""")
