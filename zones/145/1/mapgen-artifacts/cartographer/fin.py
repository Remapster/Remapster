import json,re,subprocess
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
D,R="decorator","reviewer"
H=[
h("camp-ledges",[D,R],"The two long lines across the camps are ledges, drops of about 3 yalm that the game map does not draw. They run from wall to wall: from the high side people can only drop down. They are not strays.",[905,1180,1010,1330]),
h("camp-ledge-east",[D,R],"The second of the two ledges (see camp-ledges): the west half of this camp is the high side.",[1232,1368,1272,1518]),
h("single-wall",[R],"Along most canyon walls a narrow shelf, 3 to 6 yalm wide, runs at the cliff's foot about 3 yalm over the camp floor. The wall is drawn once, at the cliff behind it, as in the traced lines and the game map. The shelf's own edge is left out on purpose: two lines that close would run together. The drops report lists it.",[640,430,1470,1840]),
h("tunnels-paper",[D,R],"The ways between the north and south canyons are covered tunnels in rock, so they have the colour of the land and thin sides. The game map draws them like the open canyon.",[736,864,1250,1186]),
h("middle-passage",[D,R],"The passage to 145/15 at (992,1024) fades inside the data, between y 1056 and 1024, where the floor sinks. A piece past its end would run into the round chamber north of it, which it does not join.",[976,1000,1008,1060]),
h("past-the-exits",[D,R],"Past both zone lines the way is drawn only as far as the game map draws it. The bend north of z410 and the dead end with a pool south-west of z412 are left out on purpose.",[780,384,1020,1660]),
h("bridge",[D,R],"A stone bridge the game map does not draw. Its ramps are open: south at the west end, north at the east end. The two thin lines are the sides of the sunken channel; people can wade it.",[812,1245,888,1315]),
h("central-pit",[D,R],"North-east part: a pool 3 yalm deep, left open with a water edge. South-west part: a rock about 8 yalm high, no floor. The game map shows plain ground here, so it needs water or a rock drawn in to make sense.",[902,1288,952,1343]),
h("den-pools",[D],"Pool in the dead end, left open with a water edge. The game map colours only the east one, at (1451,1562); this one has the same shape and depth.",[674,1484,692,1513]),
h("den-pool-east",[D],"The pool the game map colours green.",[1442,1548,1460,1577]),
h("plain-channels",[D,R],"The dark channels in the three north camps, near (816,575), (816,830) and (1008,830), are under about 1 yalm deep and people wade them. The game map shows plain ground, so they are plain floor. The small puddles in the camps too.",[796,540,1022,868]),
h("huts",[D,R],"The five round ledges are the walls of closed tower huts, about 4 yalm high: (892,1357), (1238,1256), (1297,1442), (1391,1441), (862,1455). The game map draws none. The low feet of the smaller huts have no line. The square at (1073,1759) is a tall block in the south camp.",[850,1244,1404,1768]),
h("gate-huts",[D],"The game map draws a small closed shape at the mouth of the way south, here and at (1190,1495). People walk through both, so the floor is open and plain; the shape is a landmark for you.",[904,1482,938,1506]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
open('out/report.md','w').write("""# Giddeus, map 145/1, round r0

There were no remarks and no findings.

## What I drew

- One outline of the canyons, camps and tunnels. I computed it by script from the walkable floor and the height map, then simplified it. It is not a copy of the traced lines; where it follows one, it keeps that line's id. I compared it with the ground picture and looked at the preview.
- By hand: the two ledges across the camps, the pit and rock in the central camp, the stone bridge and its channel, five huts, the block in the south camp and the two pools.
- Exits to West Sarutabaruta and Balga's Dais, and three passages to 145/15, all open.

## Left out or changed on purpose

- The edge of the narrow shelf at the foot of most cliffs, about 3 yalm high. The wall stands for both.
- The straight lines where the terrain model ends.
- Channels in the north camps and small puddles: plain floor, as on the game map.
- The ways past the two exits, beyond where the game map stops.

## Unsure

- The two ledges cut their camps from wall to wall. The heights say about 3 yalm; the game map shows open ground.
- The tunnels follow the rule for covered ways (land colour, thin sides). The game map draws them like the canyon.
- Whether the shelf edge should be the wall instead of the cliff behind it.
- Whether the pit and the pool at (683,1498) should show water: the game map has none there.

## Checks

- lint: nothing found. Both exits and all three passages are reached.
- reach names six islands: the five huts and the block, which are closed on purpose.
- drops still lists places without a line: the shelf, hut posts and feet, and the slopes in the passages. I looked at the tallest, not at every one.
""")
from shapely.geometry import Point
from shapely import wkt
o=subprocess.run(['./mgpy','svgq.py','floor','all'],capture_output=True,text=True).stdout
