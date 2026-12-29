import json
p='scratch/draw.py';t=open(p).read()
t=t.replace('data-layer="context" d=','data-layer="context" data-covered="no" d=')
for a,b in [('756,','764,'),(',948',',956'),(',1012 1141,1012',',1020 1141,1020'),('1220,1090 1220,1078','1212,1090 1212,1078'),('884,1154 884,1142','892,1154 892,1142')]:
    head,tail=t.split('for n,(a)');tail=tail.replace(a,b);t=head+'for n,(a)'+tail
open(p,'w').write(t);exec(t)
pts=[(747,1156),(755,1111),(760,1136),(811,964),(860,1145),(924,1168),(950,1179),(1092,1122),(1180,1104),(1180,1064),(796,944),(796,872),(1000,988),(1040,988),(1128,1052),(1168,1052)]
H=[{"id":"bank-outline","for":["decorator","reviewer"],"text":"The wall runs along the foot of the banks, where the dark ground of the ways ends. The green tops of the banks are not drawn as floor, though the data counts them as floor: the surveyor marked them as not floor. The traced lines ran a few px up the bank in the corners, so most were moved inward by up to about 14 px.","applies_to":{"box":[728,856,1312,1384]}},
{"id":"five-open-ways","for":["decorator","reviewer"],"text":"Five ways go on to other maps: (796,892) to 264/8, (1020,988) and (1148,1052) to 264/9, (1180,1084) and (924,1148) to 264/0. They are marked data-covered=no: seen in 3D, only the leaf roof lies over them, as over the whole wood. Thickets that open and close stand in them; no line is drawn for those.","applies_to":{"box":[760,884,1216,1160]}},
{"id":"game-map-differs","for":["decorator","reviewer"],"text":"The game map shows only tree crowns here and none of the ways, so the drawing does not match it. Shapes come from the texture and height maps.","applies_to":{"box":[728,856,1312,1384]}},
{"id":"things-in-the-way","for":["decorator","reviewer"],"text":"The surveyor names a hollow stump at (884,952) and a hollow log at (1168,1212) with the way going through them. The floor runs on there without a line. The small piece of level 1 floor near (872,960) is the top of a thing on the bank and is left out.","applies_to":{"box":[864,936,1180,1220]}},
{"id":"stumps-in-the-bank","for":["decorator","reviewer"],"text":"The round root at (1132,1113) stands against the bank and is drawn as a bulge of the wall, not as a loose ring.","applies_to":{"box":[1122,1100,1140,1124]}}]
for n,(x,y) in enumerate(pts,1):
    H.append({"id":f"bank-top-{n}","for":["reviewer"],"meant":True,"text":"Top of a bank cut by the edge of the data, about 8 to 10 yalms up; no way, so no floor.","applies_to":{"box":[x-5,y-5,x+5,y+5]}})
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Yorcia Weald [U], 264/10: cartographer, r0

No remarks and no findings were open.

## Drawn
- One floor of natural ground, level 0, with natural walls along the foot of the banks. Positions come from the texture and height maps; the game map shows only tree crowns.
- Five open ways to 264/0, 264/8 and 264/9, each with a short piece of floor beyond. All are marked as not covered: in 3D only the leaf roof lies over them.

## Changed from the traced lines
- Most lines moved toward the foot of the bank, up to about 14 px in the corners.
- Added by hand: the west bank from (862,948) to (866,1012), and the bank from (924,1142) to (938,1116). The south edge of the hollow at (896,1084) was closed.
- The point that shut the way at (924,1148) is gone.
- Left out: wall-t43b8a, wall-t485c5, wall-tabc3c and wall-td7e76. They run on top of a bank or repeat a line beside them.

## Left out on purpose
- The green tops of the banks, the passages at about 8 to 10 yalms up there, and the small level 1 piece near (872,960).

## Unsure
- Whether players can get up on the banks. The data did not test it, and nor did I; the drawing follows the surveyor.
- The ways past the data's edge are straight pieces 32 px long. Their true shape is on the other maps, whose drawings are not in this folder.
- A large tree trunk stands about 20 px past the edge at both west ways. The drawn pieces run past it.
''')
