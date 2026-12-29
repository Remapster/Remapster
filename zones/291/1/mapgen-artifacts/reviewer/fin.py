import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well and keeps the game map's composition: footpath, rivers, domes, wood and mountains are all there and in their true places, and the floor matches the walkable floor. The south bridge is drawn whole although it has collapsed, and the stone gate at the shrine is drawn as a closed bar across the only way. The rest is blemishes."
d['new']=[
{"role":"cartographer","cell":"F-12/c3","box":[777,1536,791,1559],"ids":["floor-4","wall-57","wall-58"],"severity":"medium","category":"wrong","title":"The south bridge is drawn whole but has collapsed",
"text":"The bridge at (784, 1548) is broken in the middle. The texture and the 3D view from (797, 1548) looking west show two stubs with their stones lying in the river. Along x 784 the floor ends at about y 1545 (18 yalm), falls to the river bed at 9 to 11 yalm, and starts again at about y 1550 (19.9 yalm). The game map draws no bridge here either. Right: two short stubs, floor-4 split into y 1538 to 1545 and y 1550 to 1557, with wall-57 and wall-58 split the same way and open water between them. Close no bank across the gap with a heavy line, as the data lets people wade here. The other three bridges are whole in the texture and stay as they are."},
{"role":"decorator","cell":"F-12/c3","box":[779,1544,789,1551],"ids":["footpath"],"severity":"medium","category":"wrong","title":"The footpath runs across the gap of the broken south bridge",
"text":"The footpath goes on without a break over the river at (784, 1548), where the bridge has collapsed: there is no deck from about y 1545 to 1550 (see the texture, and the 3D view from (797, 1548) looking west). Right: end the path on the north stub at about y 1545, start it again on the south stub at about y 1550, and let the river's water show between them. On the game map too the path stops at this river. The cartographer has the bridge itself in a finding of its own."},
{"role":"decorator","cell":"K-8/b4","box":[1385,1060,1399,1065],"ids":["stone-gate"],"severity":"medium","category":"readability","title":"The stone gate reads as a bar that shuts the way to the shrine",
"text":"stone-gate is a closed box 12 px wide, wider than the path and the steps, so at normal size it looks like a wall across the only way to the cleft. In 3D it is a gate with two pillars and a beam high overhead, and people walk through it. Right: the way stays visibly open, for example with only its two pillars as small shapes on either side at about x 1387 and x 1397, and nothing between them. The steps and the ten torii north of it can stay."},
{"role":"cartographer","cell":"K-8/b4","box":[1379,1053,1405,1057],"ids":["wall-61","wall-62"],"severity":"low","category":"correctness","title":"The retaining wall leaves only half the width of the steps open",
"text":"wall-61 ends at x 1389 and wall-62 starts at x 1395, exactly at the sides of the steps, but the drawn ends reach about 1.5 px farther, so only about 3 of the 6 px stay open. Right: end wall-61 at about x 1387 and start wall-62 at about x 1397, so that the full width of the steps shows."},
{"role":"compose","cell":"E-10/a2","box":[580,1264,600,1276],"ids":["water.middle-river","wall-15","wall-16"],"severity":"low","category":"design","title":"Rivers end in a straight cut on open paper",
"text":"Where a river ends away from the floor, its water stops at a straight edge and both bank lines keep their full width to the end. W-10 asks for a line that ends in the open to taper to a point. On the game map the rivers fade out here. Right: the bank lines taper and the water fades over the last piece. Also in: E-6 (682 to 694, 777), F-5 (802, 620), J-5 (1308, 592), J-9 (1254, 1164), G-12 (892, 1580)."}]
c=d['coverage']
c['F-12']="the south bridge is drawn whole though it has collapsed, and the footpath runs over its gap; river and dome are right"
c['K-8']="the stone gate shuts the way to the look, and the retaining wall narrows the steps; torii and boulders are right"
c['E-13']="south dome's edge and the end of the river beside it, clean"
c['F-5']="river follows the channel of the data, small shrine in place; the river's north end is cut off square"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 291/1 (Reisenjima)

All 39 cells looked at. Five findings: three medium, two low.

- The south bridge at (784, 1548) has collapsed in the game but is drawn whole. The surveyor's handoff `bridges` says it carries the path; the texture, heights and 3D view say otherwise. It takes two findings, as the bridge is the cartographer's and the footpath the decorator's.
- The stone gate at the shrine looks like a closed bar across the way, and the retaining wall beside the steps leaves half their width open.
- River ends are cut off square (for compose).

## Unsure

- Whether people can really cross at the broken bridge. The walkable floor joins both banks there, but I could only read the data, not try it.
- The domes: a paper ring with a flat brown shape inside. The game map has a soft dark blot with no ring. The brown is near that of a pit (W-12). I raised nothing, as L-01 allows an outline with inner shapes; an editor may want to decide.
- The small dark blot at (1054, 807) has no dome in the data. It follows the game map alone, as the decorator says.
- The wood is drawn with palms, as there is no bamboo stencil. A stencil for bamboo would suit this map.
- The ruin's walls are crowded at normal size. They follow real drops, so I raised nothing.

## Tools

- lint lists 65 loose ends: retaining walls, terrace walls and river ends that do end in the open.
- doors lists _831 and _832: both lie in the water, with no wall to open.
- drops: I compared the tallest ones listed with the pictures; they are the gate, torii, boulders and river banks. I did not go through all 2783.
- decor-check lists the footpath on ledges and bridge sides, and the domes over the river banks: both meant.
""")
