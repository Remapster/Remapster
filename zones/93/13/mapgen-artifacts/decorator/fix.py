import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='shelf-no-arrow':
        e['id']='ledges-no-arrow'
        e['text']="Neither ledge in the north of the hall has a one-way arrow. The upper shelf is closed off by its ledge and nobody walks up there, so no way leads down from it. The lower step in front of it runs out as a slope in the west, by the cartographer's word, so people get up and down there and the drop is not a way that works in one direction only."
        e['applies_to']={'box':[1034,853,1068,876]}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
t=t.replace("r0\n","r0 and r1\n",1).replace("the pillar and the short ledge in the hall are","the pillar and the ledges in the hall are")
i=t.index("- Whether players"); t=t[:i]+"""- The lower rock step in the hall: that its west end is a slope people can walk is the cartographer's reading; I did not measure it. If it is not, nobody gets up there, and it needs no arrow either.

## r1

The cartographer closed the ledge of the rock shelf and added one at the lower step before it. Nothing of the decor changes. My r0 handoff said that a slope leads up to the shelf; that was wrong, and the entry is corrected (now `ledges-no-arrow`). Neither ledge gets a one-way arrow.
"""
open(p,'w').write(t)
