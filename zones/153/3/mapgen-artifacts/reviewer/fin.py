import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the game map's chambers and tunnels in their true shape, plus the west chamber, the three ways to other maps and the exit the game map leaves out. All ways are open, walls join, and both one-way banks are real. What is left are small line faults and a height tone that is missing in the north-east."
d['new']=[
{"role":"cartographer","cell":"G-5/b4","box":[880,664,912,684],"ids":["ledge-tf06ad"],"severity":"low","category":"missing","title":"The hillock's ledge stops before its bank does",
 "text":"ledge-tf06ad ends at 882,674, but the bank goes on along the water to about 908,680: at x 890 the ground falls from -6.8 to -9.2 yalm between y 675 and 679, at x 910 from -6.8 to -8.9 between y 673 and 679. In 3D it is the same rock face as on the west side. From about x 920 on the ground slopes gently, so it is right that the rest of the south side is open. Right would be the ledge carried on along the shore, over 882,674 to 903,680, ending there on the shore line."},
{"role":"cartographer","cell":"J-11/d3","box":[1328,1418,1343,1430],"ids":["wall-tc1143","wall-t50f98"],"severity":"low","category":"missing","title":"Steep bank in the blind side tunnel has no line",
 "text":"In the side tunnel the floor rises from -8.4 to -6.05 yalm between y 421 and 426 of row 1421 to 1426 (at x 1336), about 2.4 yalm up in 1.6 yalm of way. In 3D, seen from 1336,1405 to the south, it is a rock face with the tunnel's end above it. The walkable data runs over it, so please check it: if people cannot walk up, it wants a ledge from wall to wall at about y 1423 (W-05); if they can, say so in the reply and leave it."},
{"role":"compose","cell":"J-8/c2","box":[1093,966,1325,1195],"ids":["tone.L0.b0","floor-1"],"severity":"medium","category":"design","title":"No height tone on the north-east tunnels, 28 yalm up",
 "text":"The tunnels in the north-east climb from -8.5 to about 20 yalm, yet their floor has exactly the colour of the chambers below (#eac883 at both). By mg tone one step is 15 yalm, so they should be at least one shade lighter, and the climb through I-8 should go from shade to shade (H-01, H-02). The small rock top floor-4 in D-10, at about the same height, does have the lighter tone. In map.svg all of floor-1 lies in the one tone shape tone.L0.b0, so it seems that the whole joined floor gets the tone of its main height. If so, other heights set with mg tone would not help. Also in: I-8, J-7, J-9."},
{"role":"compose","cell":"G-6/c3","box":[896,780,904,787],"ids":["ledge-8","floor-1"],"severity":"low","category":"correctness","title":"Pale sliver between floor and ledge-8",
 "text":"On the inner side of ledge-8, at about 900,784, a sliver of bare paper some 5 px long shows between the line and the floor: the drawn line bends away from the floor's edge there. The floor should reach the line all along (W-01)."}]
import re
s=open('drawing.svg').read()
print(re.findall(r'id="(wall-tc1[^"]*)"',s))
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
