import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='halls-plain':
        e['text']="The free columns in the three halls are left out on purpose: the game map draws none of them. The disc of hexagonal slabs in the north-east hall is the cartographer's laid floor (floor-3); it gets no line from me, as it is walked on and a ring there could be taken for a ledge or a hole."
    if e['id']=='stairs-south': e['applies_to']={"box":[879,1216,1041,1297]}
json.dump(h,open('out/handoff.json','w'),indent=1)
