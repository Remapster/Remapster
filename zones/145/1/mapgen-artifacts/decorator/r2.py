import re,json
p='out/decor.svg'; s=open(p).read()
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
for i,(x,y) in {2:(1238,1256),3:(1297,1442),4:(1391,1441)}.items():
    q=[(8,3),(3,8),(-3,8),(-8,3),(-8,-3),(-3,-8),(3,-8),(8,-3)]
    setd(f'tower-hut-{i}','M'+' L'.join(f'{x+a},{y+b}' for a,b in q)+' Z')
setd('gate-hut-west-fill','M929,1482 L917,1484 L909,1492 L905,1505 L911,1506 L920,1506 L926,1509 L935,1506 L940,1497 Z')
setd('gate-hut-east-fill','M1183,1480 L1196,1482 L1205,1489 L1209,1505 L1188,1507 L1179,1504 L1174,1493 Z')
a='x="928" y="1225" width="112" height="40" transform="rotate(90 972 1246)"'
assert a in s
s=s.replace(a,'x="920" y="1232" width="112" height="40" transform="rotate(90 964 1253)"')
open(p,'w').write(s)
p='out/labels.json'; L=json.load(open(p))
L['labels'][0]['note']="exits: West Sarutabaruta (rid:z410>z379); gamemap: printed at (1230, 390), arrow at (1046, 385); the arrow starts at the end of the drawn road (E-05), 68 px west of the printed one, and the name moved west with it by as much"
json.dump(L,open(p,'w'),indent=2,ensure_ascii=False)
R=["reviewer"]
def e(i,box,t,f=R): return {"id":i,"for":f,"applies_to":{"box":box},"text":t}
H=[
e("gate-huts-closed",[900,1478,948,1514],"The two domed huts at the ways south are drawn closed, as the game map draws them, with paper inside (L-01). People walk through both by arched doorways: the lines are landmark lines, not walls, and the floor under them is open."),
e("gate-hut-east-closed",[1165,1476,1213,1512],"The east one of the two huts of gate-huts-closed: the same holds."),
e("den-pool-west-not-on-game-map",[674,1484,692,1513],"The game map does not colour this pool. The data has water here, of the same shape and depth as the east pool, which it does colour, and the floorplan leaves the floor open for it. So both are ponds with the thin edge of S-04."),
e("central-pit-no-water",[902,1288,952,1343],"The pond that lay on the central pit is gone: compose fills the pit brown (W-11, W-12). The rock beside it has no fill of its own now: the floor is cut out there and the paper shows (L-01)."),
e("waded-channels-plain",[796,540,1022,868],"The dark channels in the three north camps, the one under the stone bridge and the small puddles are left without water: people wade them, the floorplan has floor there and the game map shows plain ground."),
e("palms-added",[976,1190,1080,1814],"The three palms are not on the game map. Palms grow in these camps in the game, seen in 3D (L-09 allows them then). They stand for the many there; their spots are near real ones, not exact."),
e("one-way-arrows",[880,1180,1010,1320],"Two arrows on this ledge, one for each side of its corner, west and south; one on the ledge in the east camp, at (1254,1447). The first is turned to 145 and the east one to 42 degrees instead of square to the edge, so that the heads keep clear of the walls, the bridge and the tower hut."),
]
json.dump(H,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Decorator, 145/1 Giddeus, r0

No remarks and no findings. The regeneration ticket asks for the style guide of today.

What changed:

- **One-way drops** (E-09): the red lines and small triangles are gone. Three red arrows (`rm-one-way`) cross the ledges from the high to the low side: two in the middle camp, west and south, and one in the east camp.
- **Central pit** (W-11, W-12): the pond on it is gone; compose fills it brown. The rock beside it shows the paper colour.
- **Ponds** (S-04): the pools in the two dead ends have their thin edge, on the side of the floor.
- **Huts** (L-01, L-03): the two huts at the ways south, the five closed tower huts and the block in the south camp have paper inside, so they do not read as floor.
- **Labels** (E-05): West Sarutabaruta moved 68 px west, as its arrow starts that much west of the printed one. Balga's Dais stays.
- The classes in the file are those of today.

Unchanged: three palms, plain floor for channels and puddles people wade. No stairs: the texture shows no lines across a climb.

Unsure of:

- the west pool: the game map does not colour it, the data has water there;
- the two huts at the ways south: people walk through them, but closed and filled with paper, as L-01 asks, they may look as if they block the way;
- the central pit: the data flags water at its bottom, the game map and the 3D view show none;
- two of the arrows cross their ledge at a slant, for want of room;
- the palms, which the game map does not have.
''')
