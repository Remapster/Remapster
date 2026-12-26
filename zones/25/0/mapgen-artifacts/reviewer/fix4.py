import json,re
p='out/review-delta.json'; d=json.load(open(p))
for f in d['new']:
    if 'lookout.ladder' in f['ids']:
        f['category']='readability'
        f['text']="The ladder is one line as thick as a wall and runs into wall-45 at (1540,1472), so the lookout looks tied to the cliff by a wall. decor.svg ends it at (1536,1475), but that is within 6 px of the wall, so compose closes the gap. In the texture it is a narrow plank way that ends at about (1535,1473), with grass between it and the cliff. Right: the ladder as a small closed shape with paper inside, or a thinner line that stops more than 6 px from wall-45."
d['summary']=d['summary'].replace("The ways, exits, doors and both tunnels are open","The ways, exits, doors and tunnels are open")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
t=json.dumps(d); print(len(d['coverage']),[ (f['role'],f['severity'],f['title'],f['ids']) for f in d['new']], re.findall(r'\bart\b',t))
