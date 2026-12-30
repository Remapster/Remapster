import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is right and easy to follow, but the red one-way arrow this run is for is still missing: nothing shows that people only arrive by the south way from Waughroon Shrine. Two low findings go with it: the step in that tunnel, and the one-way boat to Zeruhn Mines."
d['coverage'].update({
"I-9":"the south way lacks its red arrow at the exit line, and the step across it near y 1183 has no line (findings); the rest is clean",
"I-10":"the south way fades out and nothing shows that people only arrive by it (finding); the east way, its brown arrow and the name are right",
"I-11":"empty, rightly: the game map has only a black burnt spot here, and the data has no floor","J-11":"empty, rightly: the same black burnt spot of the game map, no floor in the data",
"K-8":"canal and banks even and clear","L-8":"the canal fades out at the data's edge; the tunnel stub is open on purpose (canal-stub); the two south lines end blunt (F005)"})
d['new']=[
{"role":"decorator","cell":"I-9/b4","box":[1112,1174,1129,1210],"ids":[],"severity":"medium","category":"missing",
"title":"The south way from Waughroon Shrine has no red one-way arrow",
"text":"E-09: the mouth of an exit that the data marks for one direction only gets the red arrow. The brief marks z3z4 at (1121, 1206) 'people only arrive here' (its marker stands in I-10, at (1123, 1256)), and the ticket of this run asks for this arrow. decor.svg has no rm-one-way at all, so the way reads as a second way out. Right: one rm-one-way pointing north, into the mines, in the middle of the tunnel. The tunnel is about 12 px wide, so take the smallest size, K 0.3 (L-06): width 33.6, height 12, transform=\"rotate(-90 1120 1195)\", x 1106.8, y 1188.7. Its tail then starts at the exit line, about y 1208, and its head ends near y 1175, past the step at y 1183, so this one arrow serves both. No brown arrow here; the shared name and the brown arrow of the east way stay as they are."},
{"role":"cartographer","cell":"I-9/b3","box":[1112,1180,1128,1187],"ids":["floor-14"],"severity":"low","category":"missing",
"title":"The step across the south tunnel has no line",
"text":"W-05 and E-09: a step of more than 1 yalm in a tunnel has a line. Rubble lies across this tunnel near y 1183. measure.py line gives 35.9 to 37.1 yalm at x 1117 and 35.8 to 36.9 at x 1120, the south side higher; at x 1123 it goes from 36.0 to 37.5. stops.geojson has a drop here too (drop.0.f030a6b6, 1.6 yalm, down to the north, no way back). It fits an exit where people only arrive. Right: one natural ledge line across the tunnel at about y 1183, from wall to wall. The decorator's red arrow crosses it. If you find a smooth way up beside the rubble, say so and leave it out."},
{"role":"decorator","cell":"H-8/c4","box":[1010,1055,1048,1070],"ids":[],"severity":"low","category":"missing",
"title":"The one-way boat to Zeruhn Mines has no red arrow",
"text":"The brief marks this way out 'people only leave here', so E-09 asks for the red arrow here too. The ticket does not name it. The texture shows the boat at (1043, 1066), south of the platform's lower arm, on a rail that runs west. Right: a small rm-one-way (K 0.3) pointing west along that rail, on the water, for instance transform=\"rotate(180 1030 1066)\" with x 1016.8 and y 1059.7: from about x 1043 to x 1010, clear of the bridge and of the south bank. The name and its leader are an editor's (by_hand) and stay. If the arrow blurs the platform at normal size, leave it out and say so."}]
d['changes']=[{"id":"F005","status":"open","why":"Unchanged: the four lines at x 640 and the two south ones at x 1536 still end blunt. It is for compose, so for the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
