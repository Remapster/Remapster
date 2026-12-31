import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Every way, hall, pool and exit is there and easy to follow, the floor now shows its height, and the change to the way to Cirdas Caverns is kept. The new rule W-07 is not on the map yet: the clefts round the three western halls and in two tunnels are still drawn as spikes. The small line between the two waters under the fall at H-9 is still missing."
d['new']=[{"role":"cartographer","cell":"E-7/b2","box":[460,840,1000,1204],
"ids":["wall-8","wall-38","wall-10","wall-37","wall-35","wall-t381f0.4","wall-t6fedf.1","floor-1","floor-7","floor-5"],
"severity":"medium","category":"design","title":"Clefts nobody can enter are still drawn as spikes",
"text":"W-07 leaves out burrows and clefts in a cave wall that nobody can enter, also where the game map draws them as spikes. The handoff clefts says these are too narrow to enter. Right: at each tip named here the wall runs straight on from one side of the cleft's mouth to the other, along the edge of the hall or tunnel, and the floor's edge follows the same line. "
"Tips, in px. North hall, wall-8: (650,856), (623,855), (603,873), (604,902), (689,842), (740,902), (754,939), (741,975), (721,990); wall-38: (603,974), (625,991). "
"West hall, wall-8: (495,1047), (475,1065), (462,1101), (476,1138), (528,1198), (566,1184); wall-38: (566,1048), (595,1047). "
"South-west hall, wall-37: (750,1111), (778,1112), (814,1099); wall-10: (721,1201); wall-35: (868,1158), (882,1196). "
"Tunnels: wall-t381f0.4 at (868,876) and wall-t6fedf.1 at (996,940). "
"The tunnel mouths of the halls stay open, the rest of each wall keeps its shape, and the west pool's walls stay as they are. Also in: D-8, E-8, F-7, F-8, D-9, F-9, G-9, G-7, H-7."}]
d['changes']=[
{"id":"F002","status":"fixed","why":"The floor now has several tones: the western halls and the bend at G-6 are lighter, the southern caves and the dips at L-5 and K-10 darker. The heights measured from K-5 to L-6 (7 down to about 0, then up to 10 yalm) agree with the steps."},
{"id":"F003","status":"open","why":"Looked at again at zoom 8: the pool and the gully are still one shape with no line between them. The texture shows the rock from about (1003,1172) to (1010,1182), and the game map draws a line there."}]
json.dump(d,open(p,'w'),indent=1)
