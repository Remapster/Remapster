rim=[(492,536),(558,550),(636,574),(690,592),(744,612),(780,596),(858,604),(944,599),(1032,604),(1116,588),(1168,556),(1232,520),(1292,492),(1340,460),(1396,428),(1448,470),(1504,520),(1556,564),(1580,592),(1562,652),(1536,728),(1524,796),(1504,852),(1488,888),(1464,916),(1470,984),(1468,1078),(1462,1144),(1465,1208),(1463,1290),(1469,1348),(1464,1410),(1460,1464),(1428,1497),(1344,1500),(1240,1489),(1144,1482),(1016,1482),(924,1475),(836,1476),(768,1408),(716,1384),(660,1336),(606,1294),(552,1262),(566,1206),(562,1104),(572,1010),(568,946),(552,884),(512,828),(506,784),(448,740),(456,692),(466,654),(482,590)]
ledge=[(562,607),(588,609),(610,609),(609,582),(605,568),(597,559)]
d=lambda p:"M"+" L".join("%d %d"%q for q in p)
p="out/drawing.svg"; s=open(p).read()
i=s.index("</defs>")+7
s=s[:i]+f'''
<g id="henge" data-name="Reisenjima Henge">
<path id="floor-henge" class="rm-f-floor_field" data-layer="floor-L0" d="{d(rim)} Z"/>
<path id="wall-rim" class="rm-s-wall" data-layer="walls" d="{d(rim)} Z"/>
<path id="ledge-rock" class="rm-s-wall" data-layer="walls" d="{d(ledge)}"/>
</g>
</svg>
'''
open(p,"w").write(s)
import json
t=[
("rim-unseen",["decorator","reviewer"],"The rim is an unseen wall on a gentle slope: no rock, bank or drop stands there, so no traced line exists. It is drawn by hand from the surveyor's corners and the edge of the reached floor. The data has no exit, so it is closed (T-06). The same grass goes on up behind it; that ground is left out on purpose.",{"box":[440,420,1592,1510]}),
("notches",["reviewer"],"The notches of walkable.geojson along the west, east, south and north edges are left out on purpose: the ground runs on there without a step, only leaves of the undergrowth lie over it. The rim passes outside them.",{"box":[440,420,1592,1510]}),
("slab-rock",["decorator","reviewer"],"A grey rock with a sloping top. The line is the ledge along its south and east faces, about 1 to 3 yalm high. It is open on the north and west on purpose: the top meets the ground there and the data has it as reached floor. It is the only rock in the clearing. People can drop down the ledge and walk back round it in a few steps, so a red arrow would say little; the decorator decides (E-09).",{"box":[548,548,618,616]}),
("bamboo",["decorator"],"Bamboo stands all round the clearing outside the rim, with low undergrowth on both sides of it. The pictures do not show the bamboo, as the surveyor took it away; mg view does. There is no water.",{"box":[380,380,1660,1560]}),
]
json.dump([dict(id=a,**{"for":b},text=c,applies_to=e) for a,b,c,e in t],open("out/handoff.json","w"),indent=1)
