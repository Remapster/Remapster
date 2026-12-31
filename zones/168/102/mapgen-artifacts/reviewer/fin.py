import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: one arena with its platform, one winding tunnel, one named exit. Walls, boulders, platform, horns and stairs agree with the texture, the heights and the 3D view. One low blemish at the open end of the exit."
d['new']=[{"role":"cartographer","cell":"I-9/d3","box":[1150,1106,1282,1164],"ids":["floor-3"],"severity":"low","category":"design",
"title":"The way past the exit ends on a faint straight line",
"text":"Past the exit to Quicksand Caves the floor does not fade out all the way (E-02). A faint level edge stays from about (1180,1160) to (1231,1161), joined to the west side, and the east side is gone by y 1145 while the west side still shows at y 1160. Seen at zoom 2 and closer. Likely cause: the end of floor-3 is cut level, from (1279,1162) to (1182,1161), but the way leans to the south-east, so the fade runs askew to that end. Right: both sides and the floor fade to nothing together, with no line across. Try an end of floor-3 square to the way there. Also in: J-9."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
