import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The maze of paths, its arenas, dead ends and three tunnels match the height map cell by cell, and both exits are reachable. The wood and the great tree of the game map are there, and both labels are clear. Only a small blemish in the west arena is left."
d['new']=[{"role":"decorator","cell":"E-9/a3","box":[592,1116,656,1179],"ids":["arena-roots"],"severity":"low","category":"correctness",
"title":"Slivers of floor colour between the root ring and the wall",
"text":"The paper-coloured band arena-roots stops about 2 px short of the arena's wall (wall-1), so thin slivers of floor colour show along the inside of the wall, clearest in the four corners, for instance at (596,1172), (600,1121) and (653,1127). Nobody walks behind the roots, so it reads as a leftover strip of floor. Right would be: the outer edge of arena-roots lies on the line of wall-1 (592,1132 / 597,1121 / 608,1117 / 635,1116 / 650,1120 / 656,1133 on the north side, 592,1164 / 599,1177 / 610,1179 on the south-west), with the opening in the south-east left as it is. The inner edge and the root lines are fine."}]
json.dump(d,open(p,'w'),indent=1)
