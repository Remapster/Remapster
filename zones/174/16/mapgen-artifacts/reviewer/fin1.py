import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="F001 is fixed: the wall runs round the rock at both corners, G-8 and F-9, and the ways beside them stay wide. W-08 is still met: the two free rocks in the south hall have a closed outline with bare paper inside. No new finding, and none is open."
d['remarks']={}; d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"wall-t31ef8 at G-8 and wall-tca1a0 at F-9 follow the foot of the rock along the points of the finding, and the floor's edge goes with them. The rock is no longer floor, the walls join without a gap, and the low shelves have no line."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## Routes')
r='''# Review r1 of map 174/16 (Kuftal Tunnel)

No finding is open. F001 is fixed: the wall runs round the rock at both corners, G-8 at about (948, 1048) and F-9 at about (820, 1126).

The ticket's rule W-08 is met: the rocks at (1025, 1035) and (1216, 1013) have a closed outline with bare paper inside. The 21 cells this review needs were looked at. Lint, reach and doors report nothing; the drops check lists the same 10 drops of up to 1.8 yalm as in r0, all low shelves or steps beside a wall.

'''+r[a:]
r=r.replace("Open; the two corners of the finding lie on this way, which stays wide.","Walked again in r1: open and wide beside both corner rocks of F001.")
r=r.replace("## Unsure\n","## Unsure\n\n- **The shape of the two corner rocks (G-8, F-9).** They follow the foot of the rock in the height map, along the points I gave in F001, and so read as narrow spurs. The game map draws both corners broader and squarer. I accept them as they are, because the shape is that of the data (M-03); an editor may prefer the broader corner.",1).replace("broader corner.\n\n- ","broader corner.\n- ")
open('out/report.md','w').write(r)
