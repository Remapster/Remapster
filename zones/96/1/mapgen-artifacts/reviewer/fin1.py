import json,re
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The rock steps in the open fields now have their ledges: 24 short lines, each within 1 px of its rock face in the height map, with open ends. The five stone walls are out. They close no way, and the rest of the map is as it was in r0."
d["changes"]=[
{"id":"F005","status":"fixed","why":"All 18 steps of the finding are drawn as ledge-20 to ledge-37, and six more of 2.5 to 3.7 yalm as ledge-38 to ledge-43. Measured against the height map, no point is more than 1 px off the face. All have open ends with floor on both sides, and no way is closed. Leaving out the lower and shorter steps is fine."},
{"id":"F006","status":"fixed","why":"The five ids are gone from the map, and the rock steps beside them have ledges of their own, such as ledge-37 and ledge-25."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## Routes'); r="""# Review r1 of map 96/1, Fort Karugo-Narugo [S], regeneration ticket

47 cells looked at. F005 and F006 are fixed, nothing new. No finding is open.

"""+r[a:]
r=r.replace("Open. Raised: rock steps without a line.","Open. In r1 the ledges in F-11, F-10, I-10 and I-9 read as steps to walk round.").replace("Open. Raised: rock steps.","Open. In r1 the ledges in H-8 and G-7 leave the way clear.")
i=r.index("- **The severity"); j=r.index("- **Small hollows")
r=r[:i]+"""- **The new ledges in the fields.** The game map draws none of them; they are there by W-05. An editor may prefer the fields plain. Nobody has tried in the game whether people can climb one. I looked at three in 3D in r0 and measured all 24 against the height map in r1.
- **Their shadows.** I see next to no shadow at the foot of these short ledges (H-06). compose makes it and the lines read well without, so I raised nothing.
"""+r[j:]
k=r.index("## Checks")
r=r[:k]+"""## Checks that are not clean

- Lint: 50 loose ends. Two are the coast's open ends, the other 48 those of the 24 ledges. All meant.
- Drops: 15 spots of 2 yalm or less. Those I looked at are low stone walls, left out by W-08.
- Decor check: 5 fills on a wall, all explained by handoffs.
- Reach, doors and labels are clean.
"""
open('out/report.md','w').write(r)
