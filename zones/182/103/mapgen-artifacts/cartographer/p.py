s=open('scratch/draw.py').read()
s=s.replace("g=[('round","""def fd(i,p): return fl(i,p).replace('floor_built','floor_field')
F4=fd('floor-4',nwm+[(863,1223),(867,1240),(861,1262),(867,1275),(845,1276),(816,1278)])
F5=fd('floor-5',nem+[(1071,1273),(1053,1281),(1030,1278),(1021,1274),(1015,1260),(1021,1236),(1019,1222)])
F6=fd('floor-6',swm+[(738,1485),(739,1498),(734,1517),(739,1530),(710,1531),(688,1534)])
F7=fd('floor-7',em+[(1382,1480),(1380,1470),(1376,1442),(1379,1429),(1372,1429),(1362,1435),(1345,1429),(1324,1433)])
g=[('round""",1)
s=s.replace("w('wall-t2a308'","F4,F5,F6,w('wall-t2a308'",1).replace("w('wall-t946d3'","F7,w('wall-t946d3'",1)
open('scratch/draw.py','w').write(s)
import json
A=["decorator","reviewer"]
def e(i,f,t,b,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
H=[
e("closed-rim",A,"The rim is closed all round on purpose: the only exit, at (1456, 1352), is a conflux on the open floor, set by hand and not exact. There is no way through the rim, so no opening, no context floor and no arrow.",[675,827,1469,1621],meant=True),
e("rim-inner-edge",A,"The walls run along the inner edge of the low parapet, where the floor ends. The traced lines on the outer edge of the stone, 5 to 12 px further out, are left out on purpose, so the drawing is smaller than the stone in the texture map.",[675,827,1469,1621]),
e("broken-stairways",A,"Two stairways climb and break off in the air: west (698-747, 1339-1365) and north-east (1443-1469, 1234-1280). A wall closes each end. No exit or passage lies there.",[698,1234,1469,1365]),
e("stairs",["decorator"],"Stairs seen; I left plain floor. North walkway: x 931-957, y about 1037-1150, down to the north. East walkway: x about 1142-1258, y 1339-1365, down to the east. West stairway: x 698 to about 740, y 1339-1365, up to the west. North-east stairway: x 1443-1469, y 1234 to about 1280, up to the north.",[698,1037,1469,1365]),
e("fountain-basin",A,"The closed line wall-1 is the inner edge of the fountain's basin, with water in it (deep in the data), so the floor is left out of it: a pond, no hole or pit. Not drawn, for the decorator: the stone rim about 8 px wide round it, the four diagonal arms with posts at the corners, and the stone tower at (944, 1352).",[896,1304,992,1400]),
e("soil-rims",A,"At four places the parapet is broken away and the ground is bare soil with plants. The edge there is a natural line and the floor has the natural colour, with no line towards the paving: people walk over it. Two free patches of soil on the large terrace, at (907, 1263) and (1036, 1330), and one on the east terrace, at (1416, 1431), are left as plain floor.",[675,1211,1382,1534]),
e("platform-spikes",["decorator"],"Seven curved stone spikes stand on the outside of the round platform's rim, evenly round it but for the south-east. They are not in the drawing.",[776,800,984,1008]),
]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Walk of Echoes, map 182/103: cartographer, r0

First drawing. There was no feedback and there were no findings.

## What I drew
- Round platform, large terrace and east terrace, with the walkways between them, all on level 0.
- One wall line along the inner edge of the low parapet, where the floor ends. Traced lines on the outer edge of the stone are left out, and the gaps between traced pieces are closed.
- The four places where the parapet is broken away have a natural edge and natural floor. The unseen walls in the data run there.
- Both broken stairways are closed at their ends.
- The fountain's basin is one closed line, with no floor in it.

## Left out on purpose
- The upper terraces, the floating islands and the low planes: nobody walks there.
- The two drops in the data at (1136, 1288-1416) and (880-1008, 1160). They lie between the planes at -32 and -50 yalm, far below the map.
- An opening for the exit: it is a conflux on the open floor.
- Lines round the low patches of soil and the posts.

## Unsure
- There is no game map to compare with. How much of the fountain and of the scenery round the rim to show is open.
- The exit's position is set by hand and not exact.
- The three free patches of soil have the colour of laid floor. They could have the natural colour too.
""")
