import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='halls-plain':
        e['text']="The free columns in the three halls and the disc of hexagonal slabs in the north-east hall are left out on purpose: the game map draws none of them. The disc is walked on and has the colour of the floor round it; a ring there could be taken for a ledge or a hole."
    if e['id']=='stairs-south': e['applies_to']={"box":[881,1216,1039,1294]}
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
a,b=r.index('- **Changed in r1**'),r.index('- **Stairs**')
r=r[:a]+"- **Changed in r2**: the walls are straight again, as in r0 (F004, the cartographer's), so the stair lines are those of r0 again. Their ends meet wall-1 and wall-17.\n"+r[b:]
r=r.replace("Palace, r1","Palace, r2")
a,b=r.index('- **North-east hall**'),r.index('Unsure of:')
r=r[:a]+"- **North-east hall**: the disc of hexagonal slabs is no longer in the drawing (floor-3 is gone). I draw nothing for it, as on the game map.\n\n"+r[b:]
r=r.replace("- The free columns in the three halls are not drawn, as on the game map.","- The free columns in the three halls and the disc are not drawn, as on the game map.")
open('out/report.md','w').write(r)
