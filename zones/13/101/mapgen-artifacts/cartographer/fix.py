p='scratch/draw.py'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('1226,603 1244,621 1249,621 1249,634','1226,603 1249,626 1249,634')
r('1374,869 1356,851 1351,851 1351,838','1374,869 1351,846 1351,838')
r('1249,838 1249,851 1244,851 1226,869','1249,838 1249,846 1226,869')
r('1284,1498','1279,1494')
r("[(B,nw,0),(B,rope,0),(B,e,0),(B,sw,0),(B,pts('1165,710 1165,762'),0)]","[(B,pts('1274,1222')+sw+nw+e+pts('1326,1222'),0)]")
r("[(B,pts('1326,838 1326,1222'),0),(B,pts('1274,838 1274,1222'),0)]","[]")
r("(B,b,0),(B,c,0)","(B,b+g[1:],0),(B,h[::-1]+c[1:],0)")
r("[(B,g,0),(B,h,0)]","[]")
r("area('gate-platform'","g=pts('823,1480 627,1480 583,1487 546,1514'); h=pts('823,1528 640,1528 608,1532 583,1550')\narea('gate-platform'")
open(p,'w').write(s)
import json
O='out/'
D,R,E=['decorator','reviewer'],['reviewer'],['editor','reviewer','decorator']
H=[
("arena-closed",R,"A single arena with no exit in the data, so its rim is closed all round (T-06). The south-west tunnel ends at y 1632 where the data ends: a wall closes it (E-01).",[500,1580,565,1640],True),
("arena-island",R,"The walked arena is one piece: hall, south way, tunnel, gate platform, plank way and south-west tunnel. It has no exit, so svgq reach calls it an island.",[500,550,1440,1640],True),
("west-ring-pale",E,"A rope fence and an unseen wall that stops people both ways cross the west way at x 1165. The way and the ring of planks behind it are drawn as a part nobody can reach, with data-unreached (F-03). reachable.geojson counts that floor as reached, but no way to it was found. Can players get there, for instance by starting there? Then the lines need full strength. The ring is broken in the south-west; that gap is real, and a tall rock pillar stands in its middle.",[655,640,1165,815],True),
("east-platform-pale",E,"A rope fence crosses the north-east ramp from 1401,601 to 1428,660. The plank platform behind it is drawn whole and pale (F-03), as the 3D view shows it. The floor data covers only its first part, up to the line from 1465,567 to 1501,635. Strictly by F-04 it would stop there; that would show an edge that does not exist.",[1401,390,1660,665],True),
("mine-gate",E,"Door _0d2: a wooden gate 48 px wide across the way at x 823, y 1480 to 1528, in a palisade that is the platform's west edge here. It may open and shut during the fight, so the way is drawn open (E-01). Does it need a marker?",[813,1460,833,1548],False),
("cage-towers",E,"Three wooden cage towers stand at the north-west, south-west and south-east corners of the hall, each shut by a hanging lattice gate. The data has no door there and unseen walls at two of them, so the line runs along the gates and the cages are left out. Do the gates rise and let enemies out? Then an editor may want openings or markers.",[1125,565,1475,910],False),
("furnace",D,"A large iron furnace stands at the north end of the hall's north part, round 1300,503. The floor ends at its front, y 557. It is the best landmark of the hall. Crates and barrels stand in front of it.",[1225,430,1375,560],False),
("low-stage",D,"The north part of the hall lies 1 yalm over the hall, with its edge at about y 640 to 652. No line, as a wooden stage under 1.5 yalms has none (W-05). The other ways and tower fronts come down to the hall by ramps; no stairs were seen on this map.",[1274,634,1326,655],False),
("pillars-left-out",D,"The big round rocks beside the ways are pillars in the void and are left out: nobody walks near their tops, and nothing is drawn round an arena (T-06). The gratings in the planks are walked on and are plain floor. Rails run along both tunnels.",[560,360,1740,1760],False),
("one-level",R,"All floor is on floor-L0. The levels 0 and 1 of the brief are cuts in one walked storey, and nothing runs over anything else.",[500,390,1660,1640],False)]
json.dump([dict(id=i,**{'for':f},text=t,applies_to={'box':b},**({'meant':True} if m else {})) for i,f,t,b,m in H],open(O+'handoff.json','w'),indent=1)
open(O+'report.md','w').write('''# Mine Shaft #2716 (13/101), round r0

First drawing. No remarks or findings to answer, and no game map to compare with.

## Drawn
- The hall, the south way, the tunnel, the gate platform, the plank way and the south-west tunnel as one closed arena. Planks have built walls, the tunnels natural ones.
- The west way with its broken ring, and the north-east platform, as parts nobody can reach, with paler lines. A rope fence closes off each.
- All edges were drawn by hand from the texture and height maps. The traced lines are only crates, posts and similar things, so none was used.

## Moved or left out on purpose
- The west edge of the gate platform is at the palisade, x 823. The planks begin 10 px further west.
- Plank ends that stick out, and nooks under about 1.5 yalms, are straightened.
- Left out: rock pillars, crates, the cage towers behind their gates, and the 1 yalm step of the hall's north part.

## Unsure
- Whether players can get to the west ring. The reach data counts it as reached, but an unseen wall closes the way from the hall.
- Whether the north-east platform is to be drawn whole. The floor data covers only its first part.
- Whether the gate on the plank way and the three tower gates open during the fight.
''')
