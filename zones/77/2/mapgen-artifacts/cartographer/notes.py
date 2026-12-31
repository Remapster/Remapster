import json
D="decorator";R="reviewer";E="editor"
H=[]
def h(i,f,t,box,**k): H.append(dict(id=i,**{'for':f},text=t,applies_to={'box':box},**k))
T="The terrace west of the hall lies 4.5 yalms lower and has no stairs or ramp. The data has an unseen wall along the whole edge that stops people both ways, so the terrace counts as a part nobody reaches: its lines are pale (F-03), the edge itself is one full line. No one-way arrow here."
for n,y in(('north',768),('south',1280)): h(n+'-terrace',[D,R],T,[550,y-128,676,y+128],meant=True)
h('main-area',[R],'The map has no exits, so the reach report calls the whole connected area an island. All rooms, corridors and both upper halls hang together.',[616,450,1498,1598],meant=True)
h('outer-walk',[R],'The rim of each terrace is drawn along the arcade, where the floor data ends. The narrow walk and parapet outside it have no floor data and are left out on purpose.',[500,585,630,1465])
for i,(x,y) in enumerate([(1372,896),(1372,1152),(1052,832),(1052,1472),(1308,704),(1308,1344)],1):
    h('shut-leaf-%d'%i,[E,R],"A shut door leaf (ar_dr_dummy_h) fills this doorway, and the data's list of doors has none here, so it is a wall line at the leaf (E-01). Does it ever open in the game? If so, take out the short line across. Everything stays connected without it.",[x-10,y-10,x+10,y+10])
h('partitions',[D,R],'The lines inside eleven rooms are carved partitions about 6.7 yalms high between pillars: an inner square open on one side, and a spur from the outer wall to the middle. They are real walls people walk round. The traced lines jog by 2 px at each pillar; each side is one straight line here.',[866,582,1366,1466])
for x,y in[(1052,512),(1436,896),(1436,1152),(1052,1536)]:
    h('pillar-%d-%d'%(x,y),[D],'A great round pillar on a round base, about 26 px across, stands in the middle of this room. The floor goes on under it; it is a good landmark.',[x-14,y-14,x+14,y+14])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Nyzul Isle, map 77/2: cartographer, round r0

There is no feedback, no finding and no game map for this map. Shapes and positions come from the texture and height maps, the floor data and the 3D view.

## Drawn
- 21 square rooms, 5 straight corridors, 8 corner corridors and the two big halls. Equal rooms have the same drawing (T-07).
- All ground is laid stone, so all walls are straight and built. The 8 doors in the brief are open, 12 px wide.
- The partitions in eleven rooms, each side as one straight line.
- The hall edge as one full ledge, and the terrace below it with pale lines, as an unseen wall stops people both ways.

## Moved or left out on purpose
- Wall niches, half pillars, corner jogs of about 1.5 yalms and the dead-end doorways: the walls run straight past them.
- The outer walk behind the arcade of the terraces: the data has no floor there.
- The four free pillars with low bases in the rooms at (1052,896) and (1052,1152): small posts. The four great pillars are left to the decorator.
- The heights of the floor colours are set to -30, 0 and 90, meant to make the terrace, 4.5 yalms lower, one shade darker.

## Unsure
- Six doorways have a shut door leaf that the list of doors does not name: (1372,896), (1372,1152), (1052,832), (1052,1472), (1308,704) and (1308,1344). They are drawn shut by E-01. Whether they ever open is a question for the editors.
- Whether anything in the game carries people to the terraces. The data has no way.

## Checks
- `svgq.py lint` names loose ends: those looked at are the free ends of the partitions.
- `svgq.py reach` names three islands: the connected area, as the map has no exits, and the two terraces.
''')
