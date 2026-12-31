import json
p='out/handoff.json';H=json.load(open(p));D={h['id']:h for h in H}
D['south-bowl']['text']=D['south-bowl']['text'].replace("The pond in it is left out of the floor.","The pond in it lies at the wall, with no floor behind it (ponds-at-the-rock).")
D['huts']['text']="The round hut at (813,1223) is open on its west side only. Its east door, the Hut Door, is shut: a built wall line closes it from (827,1215) to (828,1225) (remark hut-door-shut). The round hut at (1068,1012) is open on both sides, as people walk through it on the way to Fort Ghelsba; a landmark there must not close it. Ramps of planks lead up to the huts."
D['rocks']['text']=D['rocks']['text'].replace("The ponds are at (809,680) and (744,1303), each a gap in the floor.","The ponds are at (809,680) and (744,1303), with the same place and size as before. Each is a notch in the floor's edge now: the wall runs along the back of the pond, and the water must reach that wall and not go past it.")
D['bank-below-west-camp']['text']="The strips between the camp's ledge and the river are steep bank nobody walks, drawn as floor. The way down from the camp to the plank bridge is a ramp that turns back once: from the camp at (846,967) east between two ledges to (878,974), then west below the lower ledge to the bridge at (848,986). The game map leaves both ledges out. The upper one is ledge-26, the lower one the east end of wall-1; its free end at (872,975) and that of ledge-26 at (855,965) are meant."
c=" The brief of this run lists its top as out of reach, against what the last run found; an editor may prefer bare paper there (F-05)."
for k in('spurs','spur-by-the-hut'):
    D[k]['text']=D[k]['text'].replace("The data lets people climb its steep side.","").rstrip()+c
D['blind-caves']['text']+=" The one at (1126,1037) ends at y 1048, short of the covered way to Fort Ghelsba, which lies about 26 yalms higher: they do not join (blind-cave-under-fort-tunnel)."
H.append({"id":"river-end-at-land-bridge","for":["decorator","reviewer"],"text":"The river's south bank now runs straight to the land bridge at y 999 on both sides (river-bank-at-land-bridge). The water must end at the new bank: the ground south of it, down to y 1012, is dry. Water drawn for the old bank reaches too far there.","applies_to":{"box":[680,984,782,1014]}})
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
i=s.index('## Changed in r1');j=s.index('## Drawn')
s='''# Ghelsba Outpost, map 140/1, regeneration run, r0

## Feedback
- ponds-at-the-rock: done. The wall runs along the back of both ponds, by the points given, and the floor behind is gone. The ponds keep their place and size, the bowl its paler lines.
- river-bank-at-land-bridge: done. The south bank runs straight to the bridge at y 999 on both sides. The handoff says that the water must end there.
- blind-cave-under-fort-tunnel: done. The cave and its floor end at y 1048 with a dashed end. The covered way is untouched.
- hut-door-shut: done. A built wall line, wall-25, closes the east door. The handoff on the huts says so now.
- The change made on master, floor-36, is kept as it is.

## Found by myself
- G-8, the way from the west camp down to the plank bridge: it is a ramp that turns back once, between ledges of up to about 4 and 5 yalms. The drawing showed one open slope. The upper ledge is new (ledge-26), and wall-1 runs on to (872,975). The heights, the 3D view and the unseen wall in the data agree; the game map shows open ground.

'''+s[j:]
s=s.replace("two open doors each.","two open sides at (1068,1012), and only the west side open at (813,1223).")
s=s.replace("three loose ends, all meant: the ridge in the low ground and the river's west end.","six loose ends, all meant: the ridge in the low ground, the river's west end, the plank bridge's edge and the two ledges at the ramp in G-8.")
k=s.index('- Whether the line round the two spurs')
s=s[:k]+'''- The two rock spurs at (742,930) and (806,1190): this run's data calls their tops out of reach, while the last run found them climbable. Their floor stays, as the last review settled it. By F-05 it would be bare paper, like the two mounds at (920,1238) and (1112,1302).
- Unseen walls along the rows of palisades in the camps, most of them from one side only. They stay left out, as before.
'''
open(p,'w').write(s)
