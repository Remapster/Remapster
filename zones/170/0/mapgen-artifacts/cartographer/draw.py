import re
p='out/drawing.svg'; s=open(p).read(); s=s[:s.index('</defs>')+7]
P=lambda t:[tuple(map(int,q.split(','))) for q in t.split()]
D=lambda a,z='':'M'+' L'.join(f'{x},{y}' for x,y in a)+z
# cave, both parts joined at the tunnel mouth
south=P("807,369 780,369 753,375 726,396 698,396 680,400 674,422 644,423 622,432 599,459 590,478 590,559 597,574 617,586 626,614 636,632 671,668 834,668 851,662 862,643 908,636 920,614 940,608")
north=P("807,369 822,378 834,392 862,396 880,402 889,423 889,437 904,451")
nt=P("904,451 944,455 985,460 1108,456 1134,458 1161,463 1188,459 1215,455 1252,456 1290,460 1326,488 1348,512 1370,532 1378,566 1384,604 1394,640 1391,690 1396,728 1397,800 1400,866 1394,908 1404,944 1412,972")
ledgeE=P("1412,972 1428,992 1412,1018 1414,1046 1448,1053 1450,1076 1436,1102 1414,1130 1402,1158 1392,1182 1360,1188 1350,1212 1355,1236 1382,1248 1394,1266 1402,1292 1400,1384 1396,1430 1388,1456 1378,1476")
wt=P("940,608 1134,608 1164,626 1188,644 1242,703 1257,726 1250,770 1250,866 1258,960 1262,1032 1270,1072 1270,1100 1254,1156 1236,1190 1230,1212 1232,1242 1243,1272 1257,1284 1257,1316 1249,1334 1249,1382 1256,1402 1256,1436 1264,1462 1270,1476")
plat=P("846,505 796,505 796,494 801,488 801,476 796,471 784,471 778,476 682,476 682,588 778,588 784,593 796,593 801,588 801,576 796,570 796,559 846,559")
cave=north+nt[1:]+ledgeE[1:]+wt[::-1]+south[::-1][1:-1]
top=[q for q in plat if q[0]<=801]
W=lambda i,c,a:f'<path id="{i}" class="{c}" data-layer="walls" d="{D(a)}"/>'
F=lambda i,l,c,a,x='':f'<path id="{i}" class="{c}" data-layer="{l}"{x} d="{D(a,"Z")}"/>'
s+=f'''
<g id="cave" data-name="Cave">
{F('floor-1','floor-L0','rm-f-floor_field',cave)}
{W('wall-t2fccb','rm-s-wall',south)}
{W('wall-tf1418','rm-s-wall',north)}
</g>
<g id="tunnel" data-name="Tunnel">
{W('wall-1','rm-s-wall',nt)}
{W('wall-2','rm-s-wall',ledgeE)}
{W('wall-3','rm-s-wall',wt)}
</g>
<g id="platform" data-name="Platform">
{F('floor-2','floor-L0','rm-f-floor_built',P("796,505 860,505 860,559 796,559"))}
{F('floor-3','floor-L1','rm-f-floor_built',top)}
{W('ledge-t78c31','rm-s-wall_built',plat)}
</g>
<g id="stone-passage" data-name="Stone passage">
{F('floor-4','context','rm-f-floor_built',P("1270,1476 1378,1476 1378,1540 1270,1540"))}
</g>
</svg>
'''
open(p,'w').write(s)
