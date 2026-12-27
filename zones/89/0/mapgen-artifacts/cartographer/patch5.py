import re
s=open('scratch/build.py').read()
a=s.index('X=[P("');b=s.index('towers=')
s=s[:a]+'''X=[P("1293,404 1291,395 1284,381 1276,371 1254,392 1264,403 1272,412 1281,421 1290,420"),
P("1499,488 1497,478 1492,467 1488,452 1513,445 1516,454 1515,466 1512,476 1511,488"),
P("355,1850 342,1848 330,1847 316,1847 316,1868 330,1866 342,1865 355,1863")]
'''+s[b:]
s=s.replace("1:(780,1530,831,1562)","1:(780,1530,825,1562)").replace("4:(1325,898,1372,922)","4:(1325,898,1367,922)").replace("8:(478,1058,525,1084)","8:(485,1058,525,1084)")
s=s.replace("XX.buffer(1.5)","XX.buffer(.8)")
s=s.replace("names={'fields'","""import math
for i,(cx,cy,an,rx,ry,g,t) in enumerate([(1163,988,45,-1,1,'guntower-field','tf5e43'),(1152,1164,0,0,-1,'guntower-field','t7f63c'),(1176,1218,0,0,-1,'guntower-field','tc433c'),(1288,667,0,0,1,'north-field','t03ef6'),(1479,705,30,-.5,.87,'north-field','tc3530'),(1247,830,30,-.5,.87,'north-field','t3af33'),(1281,1346,28,.47,-.88,'south-field','t40738'),(1291,861,60,-.87,.5,'north-field','t4a85d')]):
    ux,uy=math.cos(math.radians(an)),math.sin(math.radians(an));L=(rx*rx+ry*ry)**.5;vx,vy=rx/L,ry/L
    q=lambda a,b:(round(cx+a*ux+b*vx),round(cy+a*uy+b*vy))
    deck=[q(-8.5,-4.5),q(8.5,-4.5),q(8.5,4.5),q(4,4.5),q(4,12),q(-4,12),q(-4,4.5),q(-8.5,4.5)]
    el[g].append(f'<path id="floor-{20+i}" class="rm-f-floor_built" data-layer="floor-L0" d="{D(deck+deck[:1])}"/>')
    el[g].append(f'<path id="wall-{t}" class="rm-s-wall_built" data-layer="walls" d="{D([q(4,4.5),q(8.5,4.5),q(8.5,-4.5),q(-8.5,-4.5),q(-8.5,4.5),q(-4,4.5)])}"/>')
names={'fields'""",1)
s=s.replace("used=set()","used={'wall-t960c3','wall-t7e819',*('wall-'+k for k in 'tf5e43 t7f63c tc433c t03ef6 tc3530 t3af33 t40738 t4a85d'.split())}",1)
open('scratch/build.py','w').write(s)
import json
H=lambda i,f,t,*b,**k:dict(id=i,**{'for':f},text=t,applies_to={'box':list(b)},**k)
D=['decorator'];R=['decorator','reviewer'];V=['reviewer']
json.dump([
H('glen-ford',R,'The east half of Witchfire Glen lies across the stream. The data lets people wade it (its floor crosses at about 816,716), so the shore lines there are no walls and the half is not cut off.',806,600,876,748,meant=True),
H('ponds',D,'The nine ponds are cut out of the floor and have no outline yet: water and pond edges are yours. The shores of the stream between them are drawn.',752,606,866,706),
H('streams',D,'The streams between the fields are the empty channels between two walls, wanted as water from end to end. Their banks were moved about 1 px outwards so that the water shows between the lines. The thin shore line at each mouth is where field and water meet.',895,740,1026,828),
H('streams-west',D,'As remark streams: two channels here, and one more at 746 to 768, 1632 to 1762, under the bridge.',670,1286,796,1500),
H('stream-floor',V,'The data has small patches of floor in the narrow parts of the streams, on their steep beds. They are water on the game map and are left out as floor. Whether players can slide down a stream from field to field is not settled.',700,1286,796,1500),
H('lake-shore',R,'The two lines east of the guntower field are the shores of the water the game map draws there, taken from the game map: the data has only unreached land. The water between them is yours; it fades out at the east, so both lines end free. The wall across at x 1250 is where walked floor ends.',1248,840,1880,1262),
H('gates',R,'The three gate houses are drawn as pairs of towers, with the way between them widened from about 5 to 8 px so that it stays open to the eye. The game map does not draw them. The other two are at 1535,542 and 384,1820.',1296,450,1328,466),
H('gun-platforms',R,'Eight stone gun platforms, about 4 yalm high, each with a wooden ramp: laid floor and a wall open at the ramp. The game map does not draw them. At 1163,988; 1152,1164; 1176,1218; 1288,667; 1479,705; 1247,830; 1281,1346; 1291,861. No stairs: the ramps are plain.',1140,970,1190,1230),
H('guntower',D,'The outline is Grauberg Guntower, which nobody can enter: a landmark and its label belong here.',1146,1058,1182,1081),
H('hut',R,'The wooden hut is one closed outline without a door gap: the data gives no floor inside that players reach. If it can be entered it needs a door on its north side at 656,1568. It has a porch and steps on the west side.',644,1560,672,1580),
H('skyrend-stones',D,'Only the six big standing stones of Skyrend are drawn. Smaller ones, 4 to 5 px across, run from here in a row south-east to about 872,977, and are left out as too small for walls; stencils could show them.',455,945,530,1010),
H('skyrend-west',R,'The floor goes on west of where the game map ends, to the straight edge at x 320, where the ground drops about 12 yalm to land nobody reaches. That land is left out, as on the game map.',318,988,392,1060),
H('caves',R,'Eight small dead-end caves are drawn as covered ways, closed at the inner end. The game map has none of them. This one is at F-12; the others are named cave-2 to cave-8 in the brief.',788,1528,832,1562),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Grauberg [S], map 89/0, round r0

The first drawing of this map. No findings and no feedback were open.

## Drawn
- One floor of natural ground with its natural edges. Floor and walls share the same points. The shapes come from the walkable floor and follow the traced lines; nooks of a few px are left out.
- The three exits are open, each with a short way beyond.
- The streams are channels with a wall on both sides, and a thin shore line where they touch a field. The wooden bridge is floor with built edges.
- Remarks cave-1 to cave-8: covered ways, open at the field.
- Remarks gates, gate-north-east, gate-south-west: two towers each, with the way open between them.
- Remarks guntower and hut: closed built outlines.
- Eight gun platforms with ramps, as laid floor with a wall. No remark named them; they are about 4 yalm high.

## Different on purpose
- The ways through the gates are 8 px wide instead of about 5, and the stream banks lie about 1 px further out.
- Remark east-water: the two shores of the eastern water are taken from the game map, as the data has only land there.
- Remark skyrend-west: floor is drawn to x 320, further than on the game map. The land beyond is left out.
- Small standing stones, fences and craters are left out.

## Unsure
- Whether players can enter the hut.
- Whether players can get down the streams from one field to the next.
- Whether the editors want the eastern shore as strong as a wall.
- Whether the unreached land east of the guntower field should show instead of water.
''')
