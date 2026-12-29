import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The tunnels and chambers follow the data and the game map, all six ways to other maps are open, and no wall closes a way. One tall rock in the east chamber is left out, so the map shows floor where people meet rock. No labels are needed: the game map prints only the title."
d['new']=[
{"role":"cartographer","cell":"J-9/c2","box":[1303,1139,1320,1150],"ids":["wall-t74f35","floor-1"],"severity":"medium","category":"missing",
"title":"The tall rock joined to the east spur is drawn as floor",
"text":"The handoff frozen-pool-floor leaves out two low rocks. The northern one is not low: it stands on floor at about 3 yalm, its foot rises steeply 2 to 3 yalm, and its peak is at 14.5 yalm (1312,1145). measure.py contour at 4.2 yalm gives it 31.5 square yalms, box (1305,1140) to (1319,1149), over the 9 of W-08. It joins the rock spur that wall-t74f35 draws: the saddle between them, at x 1316, is still about 5 yalm high, 2 over the floor, so nobody walks between. mg view from (1311,1160) yaw 0 and (1311,1133) yaw 180 shows one mass of rock. The walkable data and the game map do not show it, but the drop has no line (W-05), and the smaller rock pillar wall-1 is drawn. Right would be: wall-t74f35 runs on round the rock instead of turning at (1318,1145), roughly (1320,1151), (1315,1149), (1310,1149), (1304,1145), (1306,1140), (1314,1141), (1321,1140), with floor-1 cut along the same line. No hole or pit mark. The southern rock at (1303,1166) is small and can stay out."},
{"role":"compose","cell":"F-9/c4","box":[796,1156,824,1194],"ids":["floor-3"],"severity":"low","category":"design",
"title":"The two sides of the way past to map 5 fade unevenly",
"text":"Where the way past bends south, its outer west side is already pale at the corner (800,1160) and gone at about y 1178, while the inner east side is still full ink beside it and runs to about y 1190. The way seems to lose one wall before its end. Right would be both sides fading together towards the open end at y 1194 (E-02)."}]
json.dump(d,open(p,'w'),indent=1)
