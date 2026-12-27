import json, math
C=(1024,991.6)
def t(k,x,y):
    a=math.radians(72*k); c,s=math.cos(a),math.sin(a)
    return [round(C[0]+(x-C[0])*c-(y-C[1])*s), round(C[1]+(x-C[0])*s+(y-C[1])*c)]
egg=[(1024,450),(1044,457),(1057,471),(1063,486),(1065,503),(1064,519),(1059,532),(1050,543),(1043,560),(1041,580),(1039,592),(1036,609)]
egg=egg+[(2048-x,y) for x,y in egg[:0:-1]]
D=["decorator","reviewer"]
H=[]
def h(i,text,box=None,who=D,meant=False):
    e={"id":i,"for":who,"text":text}
    if box: e["applies_to"]={"box":box}
    if meant: e["meant"]=True
    H.append(e)
h("dome","The shrine's dome is a landmark and is not in my drawing: a circle round 1024,992 with radius 94, with ribs as on the game map. My ring, the four short spokes and the entrance at 1024,1081 end on that circle; without the dome they stand open.",[930,898,1118,1086])
for n,k in (("north",0),("north-east",1),("south-east",2),("south-west",3),("north-west",4)):
    q=[t(k,*p) for p in egg]; xs=[p[0] for p in q]; ys=[p[1] for p in q]
    h(f"tower-{n}","This teleport tower, an egg-shaped head with a neck, is a landmark and is not in my drawing; I drew only its landing, the floor people walk. Outline from the picture, px: "+" ".join(f"{x},{y}" for x,y in q)+". The landing must stay visible on top of the neck.",[min(xs),min(ys),max(xs),max(ys)])
h("hall","The building of the Hall of the Gods, south of its landing, is a landmark and is not in my drawing. Outline from the picture, px: 1000,1503 1008,1500 1040,1500 1048,1503 1049,1538 1055,1551 1056,1600 1055,1616 1050,1628 1040,1633 1008,1633 998,1628 993,1616 992,1600 993,1551 999,1538.",[992,1500,1056,1633])
h("basins","The dark basins in the courts are drawn as pits: nobody walks in them, and the game map shows filled shapes, not water. The data flags them as water. Add no water there unless the reviewer decides otherwise.",[656,627,1396,1351])
h("widened","Footbridges, the basins' crossings and the thin necks of the outer islands are 1 to 3 px wider than in the data, so that floor shows between their two lines.",[561,553,1502,1387])
h("broken-walkway","The outer walkway of the north-west group is broken on both sides of the middle island, as in the data; the game map draws it whole. The other three groups have it whole.",[776,672,860,746])
h("teleporters","Doors _3m2 to _3mb are pincerstones in open courts, not doors in walls, so no wall is opened for them. The courts are street, with no room outline.",[733,723,1315,1290])
h("ring","Nobody walks on the ring, the short spokes, the long pipes to the ring or the two pipes in the south. The game map draws them, so they are there with paler lines (F-03).",[830,790,1218,1284],meant=True)
h("floating","All islands float; people cross by teleporter. Exits in different groups are therefore not joined by floor.",[549,520,1520,1534],meant=True)
h("under-terraces","Short faint lines behind openings in the terrace walls are ways under the terrace to the exits: at 1371,1004 and its seven copies, at 1100,1108 and 948,1108, and at 1097,1339 and 951,1339. Set each exit's arrow at such an opening.",[677,666,1371,1339])
h("stairs","Stairs seen, left as plain floor: in the end islands two flights each, as at 1331,961 and 1321,974 on the east group (the other seven are turned or mirrored); on the middle islands one down from the inner walkway, as at 1336,1094; on the south island at 1147,1291, 1160,1295, 1056,1319 and 1067,1314 and the same mirrored at x = 1024; on the shrine's forecourt at 1100,1145 and 1111,1125 and mirrored.")
h("no-porch","The canopy over the way into the shrine, the fins beside the forecourt and the slabs at the great bridge's gates are left out: free-standing ornaments, not walls people walk round.",[1006,1081,1042,1303])
json.dump(H,open('out/handoff.json','w'),indent=1)
