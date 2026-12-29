import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id'] in('shelf-no-arrow','ledges-no-arrow'):
        e['id']='shelf-no-arrow'
        e['text']="The ledge of the rock shelf in the north of the hall has no one-way arrow: it closes the shelf off and nobody walks up there, so no way leads down from it."
        e['applies_to']={'box':[1034,853,1068,868]}
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
t=t.replace("r0 and r1\n","r0 to r2\n",1).replace("the pillar and the ledges in the hall are","the pillar and the shelf's ledge in the hall are")
a=t.index("- The lower rock step"); b=t.index("## r1"); t=t[:a]+"\n"+t[b:]
t=t.rstrip()+"""

## r2

The cartographer took the ledge at the lower step out again (F003). Nothing of the decor changes. The handoff entry on the arrows now speaks of the shelf's ledge only, and is called `shelf-no-arrow` again.
"""
open(p,'w').write(t)
