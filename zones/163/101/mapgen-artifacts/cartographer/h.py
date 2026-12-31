import json
def e(i,f,t,b,**k): return dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k)
DR=['decorator','reviewer']
h=[
e('no-exits',DR,'The data has no exit on this map, so the rim is closed all round and the whole map counts as one island. That is meant.',[510,380,1540,1670],meant=True),
e('stage-step',DR,'ledge-1 is the edge of a raised part in the north-west, about 0.7 yalm high. That is under the usual 1 yalm for a ledge. It is drawn because it is a steep rock step that the simulated walker cannot climb, and because it sets off the raised part. No red arrow: behind the pillars at both of its ends the ground rises gently to the same height.',[835,490,975,645]),
e('raised-part-reached',['reviewer','editor'],'The brief calls the raised north-west part and the west tunnel out of reach. The lines are full, not pale: the ground behind the pillars at (780, 640) and (930, 450) rises gently, and in the 3D pictures only logs hang over it. If players cannot pass under those logs in the game, the lines round this part should be pale (F-03). Has anybody walked up there?',[516,388,975,648]),
e('logs-left-out',DR,'Logs hang or lean between the pillars and the outer wall, and thin posts stand between the pillars. None is drawn: the way under the logs looks open in the 3D pictures, and the posts are under 10 px. The three unseen walls of stops.geojson are at such logs and stop people from one side only, so the way there is drawn open.',[732,400,1244,916]),
e('stage-columns',DR,'The two small closed outlines on the raised part are free-standing rock columns with lamps on them, about 1.4 yalm thick. They are no holes and no floor.',[850,528,928,605]),
e('gate',DR,'The gate _4j3 is open, about 4.6 yalm wide between its jambs. The data box of 6 yalm includes the slots in the rock on both sides. The outline runs round the front of the boulders and logs beside the gate, so the pockets behind them are no floor.',[1156,1205,1360,1340]),
e('east-end',DR,'The ground of the data ends at a straight edge here, with no exit, so a wall line closes it (E-01, T-06). The end is straight on purpose.',[1440,1400,1540,1552]),
e('rim-inside-the-rock',DR,'The rim runs where the rock turns steep, about 1.6 to 2 yalm above the floor. The texture picture goes on up to 25 px past it: that is the rock face.',[510,380,1540,1670]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Sacrificial Chamber (163/101), round r0

There were no remarks and no findings.

## Drawn

- One natural floor: the west tunnel, the round chamber, the tunnel, the gate and the south cave.
- The rim by hand, as the tracer had only short pieces of it. It follows the walkable floor without its thin spikes, where the rock turns steep.
- The eight rock pillars and the two columns on the raised part, as closed outlines with bare paper inside.
- The edge of the raised north-west part, as a ledge. It is only about 0.7 yalm high, but steep, and it sets off the raised part.
- The gate, open between its boulders.

## Left out on purpose

- The logs, the thin posts, the hanging cloths and all of level 1 in the brief: nobody walks on them.
- The pockets behind the gate's boulders, which logs fill.
- The traced line wall-tdf925 round one boulder of the gate: the rim runs round its front there.
- Lines at the three unseen walls: they are at the logs and stop people from one side only.

## Unsure

- Whether players get onto the raised north-west part. The brief says no; the heights and the 3D pictures look as if they can, behind the pillars. The lines are full. If nobody gets there, they should be pale (F-03).
- The east end of the south cave is closed, as the data has no exit there. The tunnel looks as if it went on.
- There is no game map to compare with.
''')
