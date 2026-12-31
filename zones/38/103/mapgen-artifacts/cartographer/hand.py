import json
D,R,E='decorator','reviewer','editor'
isl=[('north-west',[679,499,986,782]),('north-east',[1127,402,1369,718]),('west',[742,849,1023,1225]),('south-east',[1148,849,1349,1225]),('south',[934,1297,1214,1647])]
h=[dict(id='island-'+n,**{'for':[D,R]},text=f'The {n} ground floats alone. No floor joins it to the other four and the data has no exit on it, so its edge is closed all round.',applies_to={'box':b},meant=True) for n,b in isl]
def a(i,f,t,b):h.append({'id':i,'for':f,'text':t,'applies_to':{'box':b}})
a('gap-north-west',[D,R,E],'The ground is missing here and the 3D view shows only its empty background through it. Drawn as a closed edge without a fill, in the colour of the land outside. Editor: what does one see in it in the game, sky or black? If black, it becomes a pit.',[878,606,914,642])
a('gap-south-east',[D,R,E],'As gap-north-west: a large opening in the ground, closed edge, no fill. Editor: sky or black in the game?',[1199,990,1285,1077])
a('reward-exit',[D,R],'The only exit in the brief, "Collect reward and return to", stands at the small ruin inside the ground and is set by hand. It is no way out through the edge, so the edge has no opening.',[1236,900,1262,926])
a('markers-off-floor',[D,R],'The four memory receptacles and the chest of the brief lie outside every ground. No floor is drawn to hold them.',[640,360,1300,1500])
for n,x,y in [('north-west',736,656),('north-east',1184,464),('west',800,912),('south-east',1248,912),('south',992,1360)]:
    a('small-ruin-'+n,[D],'Small square ruin with four broken pillars on a low step people walk over: plain floor in the drawing. A good landmark, alike on all five grounds.',[x-10,y-10,x+10,y+10])
a('graveyard',[D,R],'Iron fences round a small graveyard with gravestones and bare trees. Drawn: the fences the data stops people at. Left out: a fence at x 1294, y 603 to 622, and short bits among the graves, which the barrier data does not have.',[1260,600,1336,670])
a('ruin-arcade',[D,R],'Left out on purpose: the row of pillars at x 1091 is an arcade with open arches, and at x 1117 only a pillar and ragged beams stand. People can walk through both. The pillars could be landmarks. The wooden door in the wall at about (1109,1444) is shut and the data has no door there, so the wall runs on.',[1086,1444,1132,1502])
a('ruin-corner',[R],'The brick corner is drawn from the 3D view. The barrier data does not have it, so people may be able to walk through it. West of it only a pillar at (1104,1555) and beams overhead remain.',[1092,1528,1128,1560])
a('wall-stub-south-east',[R],'Remains of a brick wall at a tall pillar. Drawn because the barrier data has it; the other fragments on this ground are smaller and not in that data.',[1305,988,1332,1004])
a('moss-lines',[D,R],'The traced lines round moss patches and paving are left out: the ground is level there.',[838,579,1326,1500])
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 38/103 Apollyon, round r0

There were no remarks and no findings.

**Drawn**
- Five separate grounds, each with natural floor and one closed natural edge from the traced line, with fewer points.
- Two openings, in the north-west and the south-east ground, as closed edges without a fill.
- South ground: the brick walls of the ruin and the corner south-east of it.
- North-east ground: the iron fences of the graveyard.
- South-east ground: one stub of a brick wall.

**Left out on purpose**
- The traced lines round moss and paving: the ground is level there.
- The arcade and the single pillars of the ruin: people can walk between them.
- The five small ruins, whose step is floor, and single posts, graves and trees.
- Floor under the chest and the memory receptacles, which lie outside every ground.
- An opening in the edge for "Collect reward and return to", which is inside the ground.

**Unsure**
- What one sees through the two openings in the game, sky or black. The editor is asked in the handoff.
- Whether the brick corner at (1124,1555) stops people: the pictures show it, the barrier data does not.
- One fence of the graveyard, at x 1294, is seen in the pictures but not in the barrier data. It is left out.
- There is no game map to compare with.
''')
