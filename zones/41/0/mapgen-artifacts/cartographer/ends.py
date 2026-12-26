import re,json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
W='L510,660 L476,660 L460,656 L462,650 L494,653 L510,652'
r('L526,660 L510,660 Z','L526,660 L510,660 L476,660 L460,656 L462,650 L494,653 Z')
r('L1140,1408 L1132,1408 L1134,1398','L1140,1408 L1138,1427 L1131,1427 L1130,1418 L1132,1408 L1134,1398')
r('L806,844 L806,777 L792,777 L792,759 L806,759 L806,700','L806,844 L806,700')
for i in ('floor-2','floor-3','wall-16','wall-19','wall-21'): drop(i)
setd('wall-15','M575,693 L562,692 L557,688 L556,664 L541,660 L526,660 '+W+' L535,651 L556,652 L563,658 L565,683 L575,684')
setd('wall-18','M1140,1378 L1142,1392 L1140,1408 L1138,1427 L1131,1427 L1130,1418 L1132,1408 L1134,1398 L1132,1376')
setd('wall-14','M806,759 L768,759 L768,777 L806,777')
setd('floor-4','M806,759 L806,777 L768,777 L768,759 Z')
r('<path id="floor-4" data-layer="context" data-unreached="1"','<path id="floor-4" data-layer="floor-L0"')
open(p,'w').write(s)
H=[
("closed-tower-gate",[756,755,816,781],"The gate to Delkfutt's Tower is closed by roots (zil_in_hani_m), so the great wall runs on across it on purpose. The way behind it is laid floor with paler lines, nobody reaches it, and it ends where the game's floor ends, at the foot of the tower. The original draws it as an open exit. No exit label and no arrow here. The roots are not drawn; the decorator may show them if the game map's look allows it."),
("closed-north-west-cave",[458,646,580,696],"Six new rocks lie across the cave at (573, 688); the line there is on purpose. The way west of them is drawn with paler lines, nobody reaches it, and it is closed at its end, since the exit in D-5 is gone. The brief's table lacks the rocks. No exit label here."),
("closed-south-east-cave",[1126,1373,1146,1430],"Five new rocks lie across the cave at (1136, 1379); the line there is on purpose. The way south of them has paler lines, nobody reaches it, and it is closed where the game's floor ends, at y 1427. The original's way went on to y 1444, past the data, as an exit. No exit label here."),
("field-is-the-map",[574,588,1238,1380],"The map has no exit left, so svgq reach calls the whole snow field with its caves an island. It is the floor players are on: it keeps full strength."),
("gate-pillars",[820,741,830,795],"The two small closed squares before the gate are pillars, unchanged from the original."),
]
json.dump([{"id":i,"for":["decorator","reviewer"],"text":t,"applies_to":{"box":b},"meant":True} for i,b,t in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Dynamis - Qufim, 41/0: cartographer, round r0

The drawing is the original's (126/0). Only the three ways whose exits are gone were changed. There were no remarks and no findings.

| place | what blocks it | what was drawn |
|---|---|---|
| F-6, gate to Delkfutt's Tower | roots `zil_in_hani_m` | the great wall runs on across the gate; the way behind it stays, with paler lines, to x 768 |
| D-5 and E-5, north-west cave | six rocks, not in the brief's table | a wall across at (573, 688); the way west of it stays, with paler lines, closed at its end |
| I-11, south-east cave | five rocks, `qf_rock1` and `qf_rock2` | a wall across at (1136, 1379); the way south of it stays, with paler lines, closed at y 1427 |

The blocks were looked at in 3D from the players' side.

**Moved on purpose.** The pieces past the three exits were on `context`. compose drew them there with strong dashes that fade out, as at an open exit, also with `data-unreached`. They are now floor of level 0, and end where the game's floor ends. The floor behind the gate is laid floor from the gate on; in the original it changed at x 792.

**Left as it was.** The rest of the drawing. `svgq finish` still names loose ends of the coast and the plateau ledges, which are the original's, and small drops along the edges of the ways.

**Unsure**

- Whether the ways behind the blocks should show at all. The game map shows neither the west end of the north-west cave nor the way behind the gate. They were kept, paler, by the rule for ways nobody can reach.
- The rocks and roots are drawn as a plain wall line; nothing says what they are.
""")
