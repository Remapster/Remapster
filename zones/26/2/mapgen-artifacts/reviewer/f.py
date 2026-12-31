import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"H-9":"The shaft west of Breakaway Bridge has bare paper where W-12 wants a pit; the ramp to 26/3 is open at the ring and fades out north.",
"I-9":"The shaft east of the bridge has bare paper too (same finding); the plank stairs to 26/1 are open at the arch, F004's hook still shows at their faded end.",
"H-10":"Southwest road open, altar steps between two low walls meet the niche, wall-7 joins it.",
"I-10":"Altar niche closed at the back, its leader starts on the table and crosses only the niche."})
d['new']=[{"role":"cartographer","cell":"I-9/a2","box":[1041,1085,1161,1218],
"ids":["wall-33","wall-34","wall-t76238","wall-t53b4e","wall-t812a6","wall-40","floor-23","floor-30"],
"severity":"medium","category":"design",
"title":"The open shaft round Breakaway Bridge is bare paper, not a brown pit",
"text":"On both sides of Breakaway Bridge the ring hall opens on a deep shaft. It has the colour of the land now, so it reads as solid rock between the bridge and the ring. W-12 makes a shaft over floor of a lower map a pit, brown, where a rim or rail keeps people out, and this run's ticket asks for that. How I can tell: mg view of the whole zone from (1088, 1150), height 60, looking down, shows dark rock walls and the floor of map 26/3 far below, no sky; from (1088, 1195) at yaw 60 and 300 the bridge has rope rails along both sides, and the ring's inner wall has sills. stops.geojson has no drop anywhere on this map, so no way to fall in is known. Right: two closed outlines with data-pit=\"1\", one west and one east of the bridge, so that compose fills them up to their lines. West: along wall-33, the ring's inner edge at both bridge ends, and the open side of the ramp to 26/3 (floor-23). East: along wall-34, the ring's inner edge, and the open side of the stairs to 26/1 (floor-30). The bridge, the ramp and the stairs are floor and stay light and unfilled; both ways stay open at the ring, at about (1047, 1206) and (1131, 1205), and no strong line should close their faded ends. The lower ways in the west halls (floor-8, floor-9) are walked floor and no pits. Also in: H-9, H-8, I-8, H-10, I-10."}]
d['changes']=[{"id":"F004","status":"open","why":"Still there at zoom 8: the west side of floor-30 turns east at (1136, 1155) and runs about 5 px along the open end, very faint. Compose makes it; stays low."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
