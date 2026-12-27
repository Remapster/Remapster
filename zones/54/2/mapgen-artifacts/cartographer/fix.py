p='scratch/draw.py';s=open(p).read()
for a,b in [("1051,1056 1049,1068 1039,1075 1035,1082 1032,1089 1027,1087 1024,1082 1004,1074","1051,1056 1050,1068 1044,1070 1043,1075 1031,1078 1026,1081 1018,1080 1004,1074"),
 ("1075,1075 1069,1075 1068,1065 1061,1056","1075,1075 1069,1075 1069,1068 1062,1063 1061,1056"),
 ("1061,1056 1065,1051 1080","1061,1056 1062,1052 1080"),("1040,1047 1049,1051 1051,1056","1040,1047 1050,1051 1051,1056")]:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
import json
B=lambda i,f,t,b,m=0:dict(id=i,**({"for":f} if f else {}),text=t,applies_to={"box":b},**({"meant":True} if m else {}))
D=["decorator","reviewer"];h=[
B("cove-mouth",D,"The Talacca Cove zone line lies across the tunnel at (864, 1380), so the map's floor ends there. The tunnel's bend past it, up to x 880, is in context and fades out; the last piece of the tunnel, to (912, 1408), is left out on purpose. The hand-placed zone marker (853, 1420) lies on the bend.",[840,1376,916,1426]),
B("caves-floor",D,"Chambers and tunnels that the game map leaves out. They are floor with walls, not a room: room 578 is only the piece at the door _jia, which people walk through, so its empty group was removed. The way narrows at the door on purpose.",[964,994,1136,1142]),
B("chamber-ledge",D,"The line inside the west chamber is a ledge round a raised part, about 3 yalms high. Its north end is open on purpose: the ground slopes down there.",[966,1014,996,1052]),
B("rock-lobes",D,"Two rocks 12 to 15 yalms high at the shore, closed outlines with no floor. They are not holes and get no fill of water.",[950,736,982,774]),
B("rock-lobe-east",D,"The same rock as at (965, 756): closed outline, no floor, no hole.",[1192,1128,1224,1162]),
B("rock-loops",D,"Thin stone loops over the sea, at (955, 930) and (1222, 1088). The game map draws both. Inside them is sea.",[946,910,966,952]),
B("rock-loop-east",D,"The second stone loop. Inside it is sea.",[1208,1072,1232,1108]),
B("planks",["decorator"],"A plank bridge joins the west islet to the path at one level: plain floor in the drawing. More planks lie in the floor at about (1064, 1172) and (995, 1290).",[1008,760,1040,778]),
B("sea-stacks",["decorator"],"Free rock stacks in the sea, not drawn by the cartographer: (892, 684), 22 yalms high, and (948, 900), 36 yalms high. They could be landmarks.",[878,668,962,914])]
for i,b in {"west-shore":[704,1088,806,1236],"west-tip":[704,1062,742,1108],"north-tip":[900,606,948,636],"east-tip":[1177,812,1218,858],"south-tip":[958,1452,988,1501],"islet-north":[968,1190,1018,1242],"islet-south":[1032,1383,1082,1434]}.items():
    h.append(B(i,D,"Floor players cannot reach, drawn with paler lines (F-03); the game map leaves it out."+(" It is open where the data ends." if "tip" in i else ""),b,1))
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 54/2, round r0

First drawing. There was no feedback and there were no findings.

## What I did

- One floor of natural ground for the whole path, with its walls and shore from the traced lines, simplified.
- The caves inside the loop are drawn as floor with walls. The game map leaves them out. Room 578 is only the piece at the door, which people walk through, so it has no outline of its own.
- The five buttresses close the path, each with a wall and a line round its sea end.
- The shores behind them and two islets cannot be reached: they have paler lines.
- Two high rocks at the shore, two stone loops the game map draws, three pillars, one boulder and the ledge in the west chamber are drawn.

## Left out on purpose

- Ship wreckage in the water and the traced lines on it, small rocks on the sea bed, boulders in the chambers and the low stone ring at (1030, 1084).
- The two free rock stacks: left to the decorator.
- The tunnel past x 880, behind the exit to Talacca Cove.

## Unsure

- The mouth to Talacca Cove. I took the zone line at (864, 1380); the tunnel goes on to (912, 1408) in the data.
- Whether the two islets are wanted: the rule draws them, the game map does not.
- The straight shores at (1082, 1205) and (1000, 1306) follow the data, where the ground seems to be cut straight.
""")
