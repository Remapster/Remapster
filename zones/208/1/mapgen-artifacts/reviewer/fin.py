import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map follows the data closely and a player who knows the game map finds the way at once; all exits, the passage and every side way are open, and the names stand clear. "
"One fault: in the south-west corner of both broken halls a slab 5 to 6 yalm over the tunnel is drawn as sand at tunnel level, with no ledge.")
d['new']=[{"role":"cartographer","cell":"I-7/c3","box":[1139,896,1166,910],"ids":["floor-11","wall-8","floor-17","wall-16"],
"severity":"medium","category":"missing","title":"The slab in the south-west corner of both broken halls is drawn as sand, with no ledge",
"text":"Between wall-8 and the tunnel mouth the map shows a pocket of sand at tunnel level (floor-11). In the data a broken slab lies there, about 7.5 yalm high, while the tunnel floor in front of it is at 1 to 3 yalm. At x 1144 the height goes from 2.8 to 7.6 yalm in one step at y 899, at x 1152 from 3.5 to 6.3 at y 896 to 898; towards x 1160 it is a steep slope of rubble. In 3D it stands as a rock face beside the tunnel. This is a drop nobody can walk up (W-05), and the slab next to it (floor-7) has its ledge. Right would be a ledge along the slab's north edge, from the end of wall-t17786 at about (1139, 900) over (1144, 898) and (1152, 898) to about (1160, 905) and on to wall-8, with the slab behind it as laid floor like floor-7. Or, if the slab counts as too small, wall-8 runs along that edge and the pocket goes. The way between the tunnel and the hall north of it stays open. Also in: E-10/c3, box 627 1280 654 1294, the same shape in the square hall (floor-17, wall-16): the slab is at about -0.6 yalm, the tunnel at about -6, and the step is at y 1281 for x 636. Treat both halls alike."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 208/1

All 50 cells looked at. One finding, medium, for the cartographer: the slab in the south-west corner of both broken halls (I-7, E-10) is drawn as sand at tunnel level.

## Unsure

- Severity of that finding. The drop is 5 to 6 yalm and clearly wrong on the map, but the spot is small (about 27 by 14 px) and leads nowhere, so no player goes wrong by it. An editor may see it as low.
- Tone by height. Floors from -9.8 to 20 yalm have nearly the same colour. That is mapgen's own scale (one step is 15 yalm, no points are set), so it is no finding.
- The way past the passage to 208/2 is a guess of the cartographer. Seen from above in 3D the tunnel runs on south there and bends a little; I did not compare it with the drawing of map 208/2.
- The two pillars of the great hall rest on the brief and the handoffs; my one 3D view of the hall did not show them.

## Flagged by the tools and fine

- reach: the six islands are the tops of broken slabs. People can only drop off them, as the handoffs say.
- drops: apart from the finding, those I looked at are rubble slopes, the feet of walls, small boulders, or floor past the zone lines that is not drawn.
- labels, leaders, doors and lint: nothing found.
""")
