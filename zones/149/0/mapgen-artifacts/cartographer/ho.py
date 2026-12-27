import json,re,math
H=[]
def e(i,f,t,b,m=False):
    x={"id":i,"for":f,"text":t,"applies_to":{"box":b}}
    if m: x["meant"]=True
    H.append(x)
D,R,S=["decorator"],["reviewer"],["surveyor"]; DR=D+R
e("river-water",D,"The river has no floor: it is the space between its two walls, with water from wall to wall except on the gravel banks (floor with a thin shore line). The west arm ends open at (521,925) and the north arm at (1016,737), where wooden barriers stand in the river.",[517,720,1270,1460])
e("pond",D,"Pond at Devil's Finger: the closed ledge is the drop to the water. The plank platform and its gangway stand over it on the upper level.",[1226,968,1330,1064])
e("wells",D,"Four pools at the ends of ways, and one at the south end of the river, have a wall round them, a ledge on the side of the floor, and no floor. The data has water about 7 yalm down in them. The game map shows three as small gold shapes, at (606,1001), (995,1240) and (1577,1122); the north one at (1129,740) and the south one at (1252,1448) are not on it.",[586,712,1592,1462])
e("abbey",DR,"Bellenorque Abbey is gold on the game map, so it has no room outline and doors _457 and _458 show no opening (R-06). Its floor is plain, for the gold shape to go on top. Steps lead up to its north door near (1041,1040).",[1028,1036,1068,1090])
e("lift",DR,"The plank bar at the west edge of the hill is the lift and its upper landing, open to the hilltop. The foot is below it on the terrace. It may want the label for a lift.",[992,1058,1026,1080])
e("hilltop",R,"The hilltop is walled all round on purpose: 5 to 6 yalm above the terrace, and reached by the lift. The double line is a trench; I drew it about 2 px wider than it is so that its two lines stay apart.",[1008,1012,1090,1110],True)
e("cave-mouth",DR,"Passage z45a: the way dips into the hill at (1098,1076) and runs south under the terrace. It is drawn as a covered way with dashed sides on top of the terrace floor.",[1088,1066,1118,1106])
e("game-map-extra",R,"Not on the game map, but walkable in the data: the north pool and its way, and the banks at the south end of the river. The four tunnels to Monastic Cavern are not on it either.",[1016,712,1140,762],True)
e("broken-bridges",DR,"Two broken bridges, near (1110,1003) and (995,1115), are not drawn: they do not cross the river. The rocks that carried them in the water are left out too.",[976,990,1132,1140])
e("short-tunnel",R,"The way past z454 is only 25 px long, as the way south of it would be cut otherwise.",[1236,1198,1254,1228])
e("huts",R,"Raised hut floors in the camps are plain floor without a line, as the game map shows none.",[660,740,1500,1300])
n=0
for l in open('scratch/finish.txt'):
    m=re.match(r"  island .*?, box ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+), cells",l)
    if m:
        b=[float(x) for x in m.groups()]
        if any(h.get('meant') and all((h['applies_to']['box'][0]<=b[0],h['applies_to']['box'][1]<=b[1],h['applies_to']['box'][2]>=b[2],h['applies_to']['box'][3]>=b[3])) for h in H): continue
        n+=1; e(f"river-bank-{n}",R,"A gravel bank in the river: walkable in the data, with water on its open side. No way over land leads to it.",[math.floor(b[0])-2,math.floor(b[1])-2,math.ceil(b[2])+2,math.ceil(b[3])+2],True)
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 149/0 (Davoi), round r0

There were no findings and no feedback.

## How it was drawn
- Walls and floors come from the walkable floor and the height maps, not from copies of the traced lines. Neighbouring shapes share their edge, so the floor ends on the wall. Lines that lie on a traced line carry its id; the others have ids of their own.
- I compared the preview with the game map over the whole map: the ways, camps and river agree within a few px.

## Different from the game map, on purpose
- The river has walkable gravel banks. The largest are floor with a thin shore line; those under about 130 square px are left to the water.
- Added: the north pool and its way, the south end of the river, and short covered ways at the five passages to Monastic Cavern.
- The river's west and north arms end at the wooden barriers in the water; the data goes on a little further.
- The trench round the hilltop is about 2 px wider than in the data.

## Left out
- The two broken bridges and the rocks under them, lines round the raised hut floors, the abbey's outline (gold on the game map), and stairs.

## Unsure
- Whether people can wade along the river. The data has the bed as water and the banks as separate floor. If they cannot, the north pool and the banks are out of reach and should have paler lines (F-03).
- What the pools at the ends of the ways are: the data has water in them, the game map gold on three.
- Whether the covered way of z45a reads well over the terrace, as it is short and close to the river wall.
- `svgq.py finish` still lists drops without a line. I read the tallest 40, not the rest: those are mostly the abbey, hut floors, bridge posts and steep banks.
""")
