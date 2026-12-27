import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']["J-6"]="the tunnel at a3 is drawn open over a heap of boulders that the game map closes (finding); the wide loop is clean"
d['coverage']["J-7"]="loop and crossing clean. Narrow spot at d1: the game map closes it, but the floor over its rocks climbs at most 0.9 yalm at a time, so open is fair"
d['new']=[{"role":"cartographer","cell":"J-6/a3","box":[1238,770,1254,784],"ids":["wall-5","wall-8","floor-1"],"severity":"medium","category":"wrong",
"title":"The tunnel is open where a heap of boulders closes it",
"text":"Between wall-5 and wall-8 the drawing lets the tunnel run on. The game map ends both arms here, each with a rounded end. The data agrees: on a grid of 1 px the floor is at about 15.9 to 16.3 yalm on both sides, and a heap of boulders at about 18.7 to 18.9 yalm lies across the whole width from y 773 to 779. The easiest way over it still has a step of 1.3 yalm from the north and 1.2 from the south, and most of it is 1.8 to 2.8; the brief gives a climb of 1.0. measure.py drops lists the spot too (2.0 yalm, no line). Right: the north arm ends at the heap at about y 773 and the south arm at about y 779, each closed by a wall line that joins wall-5 on the west and wall-8 on the east, with no floor of floor-1 between them. The second narrow spot, at 1313,840, is not part of this: there the steps are 0.9 yalm at most, so it can stay open. If you have proof that people get over the heap here, say so and leave it."}]
json.dump(d,open(p,'w'),indent=1)
