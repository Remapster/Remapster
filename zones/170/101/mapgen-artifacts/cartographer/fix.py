s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("(788,987),(757,1022),(749,1042)","(788,987),(784,1004),(760,1026),(749,1042)")
r("hallR=M(hallL)","hallR=M(hallL[:hallL.index((808,1232))+1])+[(1190,1224),(1174,1227),(1168,1240),(1170,1256),(1181,1276),(1179,1300),(1160,1312),(1130,1340),(1082,1347),(1063,1354)]")
r("dN=[(1012,830),(1005,833),(998,867),(990,882),(997,897),(1012,904)]","dN=[(1012,830),(1006,832),(1004,838),(1000,864),(992,874),(990,882),(992,890),(1003,901),(1012,904)]")
r("dW=[(884,1115),(868,1121),(862,1136),(863,1142),(844,1167),(848,1174),(858,1174),(879,1157),(899,1152),(905,1136),(899,1121)]","dW=[(884,1115),(875,1117),(864,1127),(862,1136),(863,1141),(846,1162),(844,1167),(847,1173),(853,1176),(858,1174),(879,1157),(892,1157),(903,1145),(905,1136),(903,1128),(892,1117)]")
r("1206,","1209,");r("1212,1557","1209,1557");r("1212,1578","1209,1578")
open('scratch/draw.py','w').write(s)
import json
B=["reviewer"];D=["decorator","reviewer"]
h=[
("islands",B,"The hall north of the pool, the hall south of it and the lower north tunnel are parted by ledges people can only drop down. They are meant to be closed off from each other. The drop lets people get down from north to south only.",[752,690,1272,1000],1),
("lower-north-tunnel",B,"The lower part of the north tunnel lies north of the ledge near y 700. Its closed shape is meant.",[957,417,1125,704],1),
("south-part",B,"The hall south of the pool, the south tunnel and the warp chamber are one closed area: the arena has no exit.",[749,985,1314,1636],1),
("north-part-reach",["reviewer","editor"],"Nobody can walk up from the south hall to the ground north of the pool by the data: the ledges beside the pool are over 1 yalm high. The data has it reached by a drop only and its north-east part out of reach, though the pictures show open ground with no step there. I drew it all as floor with full lines. If players never get north of the pool, those lines should be paler (F-03).",[797,417,1236,987],0),
("north-tunnel-end",["reviewer","editor"],"The north tunnel stops at a straight cut where the data ends, with no exit in the data. I closed it with a wall line, as an arena without an exit has no opening (E-01 and the battlefield page).",[1080,417,1126,476],0),
("one-way-ledges",["decorator"],"Three ledges with a drop one way: on both sides of the pool at (816, 986) and (1208, 986), down to the south, and across the north tunnel at (1012, 699), down to the north. No way leads back up at any of them. They need the red arrow (E-09).",[788,694,1236,988],0),
("domes",D,"The three stone domes are closed outlines with bare paper inside: solid, about 5 yalm high, and people walk round them. Draw any detail inside these outlines and no second outline.",[844,830,1180,1176],0),
("pool",D,"The closed line is the edge of the pool, with no floor inside and no mark, as it is water and no pit (W-12). Fill it up to the line. The dark shaft in its middle is part of the pool and has no outline.",[844,925,1180,1124],0),
("platform",D,"The stone platform is 2.5 yalm high, solid, and no bridge: nothing runs under it. The steps go up on its west side, from x 1204 to 1230 between y 1557 and 1578; I left plain floor for them. The two free line ends beside the steps are meant. The two small round posts at its west corners are left out.",[1204,1541,1279,1594],0)]
json.dump([dict(id=i,**{"for":f},text=t,applies_to={"box":b},**({"meant":True} if m else {})) for i,f,t,b,m in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Full Moon Fountain, 170/101, round r0

There was no feedback, no finding and no game map. Shapes come from the texture and height maps, the walkable floor and the 3D view.

## Drawn
- One natural floor for the hall and both tunnels, with a closed rim. The rim follows the foot of the rock. The traced rim was rough, so most of it is redrawn with few points; false lines across the floor and small loops are left out.
- The pool as one closed line with no floor inside. The lines traced on its bed are left out.
- Ledges on both sides of the pool and across the north tunnel.
- The three stone domes as closed outlines, and the stone platform as built floor, open at its steps.

## Left out on purpose
- Low ridges in the ground north of the pool: under 1 yalm.
- The boulder at the west end of the tunnel ledge (956, 702): the wall runs in front of it.
- The round posts at the platform's corners.

## Unsure
- Whether players ever get north of the pool. The data has that ground reached by a drop only, and its north-east part out of reach. I found no wall or step there and drew it as floor with full lines.
- The end of the north tunnel. The data stops at a straight cut with no exit, so I closed it with a wall.
""")
