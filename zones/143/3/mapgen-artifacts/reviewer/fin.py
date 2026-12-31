import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All four changes this run is for are on the map: the six shut gates, the three closed tunnel ends, the closed east rockfall and the pale north half of the gallery. Every hall can still be reached and the map is easy to follow. One new low finding: the shelf in the south-west cave has a gap in its ledge where the ground is too steep to walk up."
d['remarks']={"cartographer:"+k:"followed" for k in("closed-gates","cut-ends-closed","east-rockfall-closed","gallery-north-unreached")}
d['coverage']['G-10']="cave and tunnel are right, but the ledge of the shelf in the west has a gap where the data has a sharp step (raised, low)"
d['new']=[{"role":"cartographer","cell":"G-10/a1","box":[842,1229,870,1265],"ids":["wall-19","ledge-tba459","floor-12"],
"severity":"low","category":"correctness","title":"The ledge of the mushroom shelf has a gap where nobody can walk up",
"text":"The gap between wall-19 and ledge-tba459, from (856, 1239) to (854, 1249), reads as a way up to the shelf. The height map has no slope there but a sharp step: at x 854 to 856 the ground rises from about 31.2 to 32.4 yalm, 1.1 to 1.3 yalm on each line I measured from y 1238 to y 1250. A second sharp step, up to 33.4 yalm, follows at about x 848. The brief lists this shelf, 212 square yalms, as out of reach. W-05 allows a gap only at a smooth slope with no sharp edge, so the handoff mushroom-shelf (about 1 yalm, taken as walkable) does not hold. Right: one ledge line from wall to wall, joining the two pieces along the lower step, by about (854, 1242). The shelf is then raised ground nobody can get onto, so F-05 asks for bare paper on it, with no floor from floor-12. The game map draws nothing here."}]
d['changes']=[{"id":"F005","status":"open","why":"Unchanged: the four lines at x 640 and the two south ones at x 1536 still end blunt. It is for compose, so for the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
def line(start,new):
    global r
    L=r.split('\n'); i=[k for k,x in enumerate(L) if x.startswith(start)]
    assert len(i)==1,start
    if new is None: del L[i[0]]
    else: L[i[0]]=new
    r='\n'.join(L)
r="""# Review r0 for regeneration ticket #918, 143/3, Palborough Mines

The four changed remarks are all on the map:

- closed-gates: six straight lines, wall-28 to wall-33, each from wall to wall with floor on both sides. The gate at (928, 1152) stays open.
- cut-ends-closed: wall-36 in L-8, full; wall-34 and wall-35 in G-7, pale. The canal's ends stay open.
- east-rockfall-closed: both arms end rounded, with bare paper between them and full lines.
- gallery-north-unreached: two full fence lines, the arc north of them pale, the hole closed and filled.

One new finding, low, for the cartographer: the ledge of the shelf in the south-west cave (G-10) has a gap where the ground makes a sharp step. F005, the blunt ends of the canal's lines, stays open: low, for compose.

I-11 and J-11 are empty on purpose: the game map has only an ink blot there.

"""+r[r.index('## Routes'):]
line("- North halls to the west tunnels","- North halls to the west tunnels: H-7, G-7, G-8. The gates at (992, 896), (1056, 896) and in the big hall read as shut, and each hall has another way in. The west tunnel ends at the rockfall, with the pale, closed tunnel behind it.")
line("- North halls to the east tunnels","- North halls to the east tunnels and the cave in J-6: I-7, J-7, J-8, J-6. The gates at (1152, 928) and (1216, 992) read as shut. The way to J-8 goes by the north corridor and round the east side; the rockfall at (1248, 952) closes both arms.")
line("- Elevator to the north passage","- Elevator to the north passage and the mill chamber: I-8, H-8, H-7, I-7, I-6. The two fences and the pale arc show that the north half of the gallery is out of reach.")
line("- Canal to the south-west halls","- Canal to the south-west halls and cave: G-8, G-9, H-9, G-10. The gate at (992, 1152) reads as shut, the way round by G-9 is open. In the cave the gap in the shelf's ledge looks like a way up: raised.")
line("- Along the canal","- Along the canal: E-8 to L-8. Both ends fade out; the stub in L-8 is closed.")
line("- **The two rockfalls.**","- **The shelf in G-10.** The step is 1.1 to 1.3 yalm, only just over what people can walk up. The data calls the shelf out of reach; I know of nobody who has tried it in the game. Earlier reviews let the gap pass.")
line("- **The tunnel stub in L-8**",None)
line("- lint:","- lint: nothing found.")
line("- reach:","- reach: the two islands are the tunnel behind the west rockfall and the north half of the gallery, both meant (F-03). Exit z3z4 counts as shut because of the step's line; people only arrive there, so that is meant too.")
sub("the one at (849, 1237) is the shelf of the handoff mushroom-shelf.","those round (849, 1237) and (854, 1246) are the shelf in G-10, raised.")
open('out/report.md','w').write(r)
