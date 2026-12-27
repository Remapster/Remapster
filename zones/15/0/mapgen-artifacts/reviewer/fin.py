import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: the valley, its hills, the roads and the ways of the pass match the texture and the game map, and every way is open. The walls follow the foot of the rock, and nothing drawn needs a change. The one finding is about three hand-placed marker points that lie on the rock, for the editors."
d['new']=[{"role":"data","cell":"D-7/c4","box":[520,916,544,940],"ids":[],"severity":"low","category":"correctness",
"title":"three martello markers stand on the rock, outside the floor",
"text":"The hand-placed martello points at (532, 928), (974, 866) and (1423, 877) lie behind the drawn wall, by about 11, 10 and 1 px. The height and texture maps show steep rock at the first two and the foot of the rock at the third, so the walls are right and the points are off. The cartographer names the nearest floor: (515, 927), (990, 865) and (1418, 882). Please check the true positions in the game and move the points; the drawing needs no change. Also in: H-7, K-7."}]
json.dump(d,open(p,'w'),indent=1)
