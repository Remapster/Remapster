import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='hall-floor-plain':
        e['text']="This takes back what I wrote in r0: the two high spots at (1036, 1152) and (1068, 1152) do not hang from the ceiling. They are urn-like ornaments that stand on low plinths on the hall floor, each about 3 yalms (5 px) wide; the cartographer's hanging-blocks says the same. They are left out because they are that small and the game map does not draw them. The walkable floor has no gap there. The pale slabs round them are low paving that people walk over, also left out."
    if e['id']=='no-decor': e['applies_to']['box']=[887,795,1112,1208]
    if e['id']=='ramps-plain': e['applies_to']['box']=[983,855,1093,1101]
json.dump(d,open(p,'w'),indent=1)
