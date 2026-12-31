import json,re
fb=json.load(open('cartographer.feedback.json'))['remarks']
t=next(r['text'] for r in fb if r['id']=='neighbour-caves-east')
dr=open('drawing.svg').read()
def d(i): return re.findall(r'([\d.]+),([\d.]+)',re.search(r'<path id="%s"[^>]*? d="([^"]*)"'%i,dr).group(1))
for n,w in zip(range(1,7),range(123,129)):
    seg=re.search(r'Line %d: ((?:\(\d+,\d+\)\s*)+)'%n,t).group(1)
    a=[tuple(map(float,x)) for x in re.findall(r'\((\d+),(\d+)\)',seg)]
    b=[tuple(map(float,x)) for x in d('wall-%d'%w)]
    print(n,w,len(a),len(b),'missing',[p for p in a if p not in b],'extra',[p for p in b if p not in a])
print([i for i in ('floor-80','floor-82','floor-83','floor-84','floor-85') if 'id="%s"'%i in dr])
p='out/review-delta.json'; D=json.load(open(p))
D['summary']="All six new cartographer remarks and both red arrows are on the map, and the sides of the ways past both exits to Caedarva Mire are solid now (E-02). All ways, both exits and all four doors are open. One blemish is new: a speck of water shows on the pale land in F-10."
D['remarks']={
"cartographer:north-neck-step":"Followed: ledge-117 closes the neck from wall to wall on the points given.",
"cartographer:east-ledge-end":"Followed: ledge-48 runs on to the rock wall at (1079,742), no gap at the east end.",
"cartographer:neighbour-caves-east":"Followed: all six lines are there at half strength, the floors in context, the old short ways gone, the gates and the way in F-10 open.",
"cartographer:northern-island-unreached":"Followed: outline, both rocks and the neck's walls north of the ledge are pale, all south of it is full.",
"cartographer:tunnel-shut-at-rock":"Followed: both ends are rounded with bare paper between them, the lines north of the rock are full and the doorway is open.",
"cartographer:north-shore-step":"Followed: ledge-119 runs on the points given, ends in the open at (1063,702) and has no arrow; the way beside it is open.",
"decorator:north-neck-arrow":"Followed: a small red arrow points south across ledge-117, 1 px lower than asked, which is fine.",
"decorator:east-ledge-arrow":"Followed: a small red arrow points south across ledge-48.",
"reviewer:tunnel-shut-at-rock":"Followed: I looked at the closed tunnel and the full lines north of it as wanted, raised neither, and checked that the way up from the shore is open."}
D['new']=[{"role":"decorator","cell":"F-10/d4","box":[812,1313,820,1320],"ids":["water.sea"],"severity":"low","category":"correctness","title":"A speck of water shows on the pale land at the way west","text":"At about (814,1316), just north of the opening at (814,1323), the edge of water.sea reaches 2 to 3 px past the pale line wall-127, so a small green corner lies on the land side, above the end of the dark wall. It shows only close up. Right: move the points of water.sea there back to the line, from (814,1319) by (815,1316) to (824,1312), so that the water ends under it. The rest of the water stays as it is."}]
D['coverage']['F-10']+=" One speck of water at (814,1316) crosses the pale line: raised, low."
json.dump(D,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0 of map 54/1, Arrapago Reef, regeneration ticket #882

All nine new remarks are followed, and the sides of the ways past both exits are solid (E-02). One new finding, low: a speck of water on the pale land in F-10.

## Routes

- Exit east (J-6) to the shore in I-6 and the ledge in H-6: open by the tunnel. ledge-48 stops people from the south, and its arrow shows the way down.
- North wreck (G-6) to the pillared cave (J-5): by its west end, G-5, H-5, round the south end of ledge-119 and into the tunnel. Open all the way, the doorway too.
- The closed tunnel (I-5, I-6): reads as two dead ends with rock between, as wanted.
- Northern island (F-4 to G-6): pale, and the arrow at the neck points away from it, so a player sees that nobody goes up there.
- Shore in I-6 by J-7 and I-7 to the two gate chambers in I-8, then west by H-8, G-8 and F-7 to the west wreck (E-7): open.
- The four iron gates by the pale caves (J-8, I-9, J-9): each gate is open, and the caves show which belong together.
- H-9 by the middle wreck to the high terrace and its gate (I-9): open by the planks. ledge-40 and ledge-41 look shut from both sides. The data has unseen walls along both, so they need no arrow.
- South wreck (H-10) to the exit south (I-12): open by H-11 and I-11. ledge-44 and ledge-45 close the terrace on both sides, also with unseen walls.
- South reef (G-10) to the way west (F-10): open, and goes on into the pale land.

## Tools

- `reach` says NOT OK for eight points without drawn floor. Those at the gates are the rock beside a gate whose way is drawn. Those toward 54/10 are seabed, shallows or rock.
- `lint` lists 18 loose ends. All are ends of ledges in the open, or the strip's open end at the data's edge.
- `drops` lists 112 without a line beside walked floor. I looked closely at three spots: the bridge end in G-6, the ground in E-7 and the south wreck's stern. None needs a line. I did not follow up the rest one by one.

## Unsure

- **The floor of the pale caves** is almost the colour of the paper. compose makes it so, and the lines carry the shape, so I raised nothing. The editors may want it a little stronger.
- **The passage under the ridge at (729, 832)** is drawn as open floor, as before. The game map does not show it, so E-08 could ask for a covered way.
- **The north-east strip** is pale from the data only. Nobody has tested it in the game.
- I did not see maps 54/4 and 54/10. I checked the pale parts against the remark's points only.
''')
