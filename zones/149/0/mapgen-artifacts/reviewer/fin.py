import json
p='out/review-delta.json'; d=json.load(open(p))
c=d['coverage']
c['F-7']="camp edge joins and matches; its solid huts are missing, see the finding"
c['F-9']="the palisade across the way at the crossing is missing, and with it the one-way arrow; the walls join"
c['G-9']="north camp mouth and edge join; huts at its south end missing, see the finding"
c['I-10']="ways and bridge join, edges solid; two leaders cross, 12 px and more apart"
c['J-10']="ways, fork and river bank join; the way slopes gently into the river; end of z454 clear of the wall below"
c['J-11']="south end of the river, its banks and the pool join and are closed"
d['summary']=("Walls, ways, river, exits and names follow the data and the game map well, and the map looks drawn by hand. "
"One thing misleads: west of the crossing in F-9 a palisade closes the way from cliff to cliff, and the map shows it open. "
"The solid huts in the camps are left out as well.")
d['new']=[
{"role":"cartographer","cell":"F-9/c2","box":[774,1106,790,1136],"ids":["wall-946","wall-t65635.1"],"severity":"high","category":"missing",
"title":"The palisade across the way west of the crossing is missing",
"text":"The map shows an open way from the crossing at (800,1110) west to Maison de Beaulaurand. In the game a palisade about 3 yalm high closes it from cliff to cliff. The height map has it at (779,1117), 0.2 to 3.2 yalm, and ./mg view 149 0 --at 805,1120 --yaw 268 shows it whole. walkable.geojson splits there: all floor west of it, 5636 yalm² in (479,1049) to (784,1314), is a piece of its own. A player coming from the crossing would walk into a closed end. Right: one built line (it is a fence of stakes, W-01) from wall-946 near (778,1110) by about (782,1121) to wall-t65635.1 near (783,1132), ending on both walls without a gap (W-04). W-08 has such a thing drawn when it changes how a player walks through the zone. The floor runs on under it on both sides. People can still cross it eastwards over a plank, which is the decorator's: see the finding on the one-way arrow at the same place. Please give reach a handoff for it, as the way is meant to be closed."},
{"role":"decorator","cell":"F-9/c2","box":[768,1112,802,1130],"ids":[],"severity":"medium","category":"missing",
"title":"No one-way arrow over the palisade in F-9",
"text":"A plank leads up from the west over the palisade that closes the way at about (783,1122). It climbs evenly from 0.2 yalm at (750,1126) to 3.8 yalm at (785,1122), past the stakes, and ends there with a drop to 0 yalm. So people get from the Maison de Beaulaurand side to the crossing, but not back. E-09 asks for a red arrow there: the stencil rm-one-way on decorations, its anchor on the palisade's line at about (783,1122), pointing right (east), so not turned, or only a few degrees along the plank. It needs the line the cartographer is asked for at the same place; place it on that line."},
{"role":"cartographer","cell":"F-7/d3","box":[704,744,1490,1258],"ids":[],"severity":"low","category":"missing",
"title":"The solid huts in the camps are not drawn",
"text":"The handoffs huts and huts-trees call them raised floors on stilts with ground people walk on beneath. The ones in the camps are closed tents that stand on the ground: ./mg view 149 0 --at 760,880 --yaw 200 --pitch -5 shows two. walkable.geojson leaves a hole of 52 to 61 yalm² for each, far over the 9 of W-08, so people walk round them, and the map does not say so. W-03 has a beastmen fort straight at its huts. Right: a simple straight outline of four corners for each, about 10 by 16 px, turned as in the texture, with the floor left as it is. The middles, from the holes: north camp (714,815), (753,802), (785,778), (740,848), (796,879), (834,882), (756,904), (822,910); south camp (724,1201), (747,1227), (782,1218), (848,1246), (888,1234), (910,1216), two side by side in (798,1220) to (815,1257), two in (864,1181) to (891,1207); east camp (1333,1208), (1341,1229), (1380,1232), (1392,1189), (1424,1182), (1440,1170), (1479,1144). The game map draws none of them; if you refuse for that reason, say so, and I will judge it. Also in: F-6, G-7, F-9, F-10, G-9, G-10, J-9, J-10, K-9, K-10, L-9."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
