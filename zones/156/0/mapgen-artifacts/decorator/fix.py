import json
p='out/handoff.json'
d=json.load(open(p))
for e in d:
    if e['id']=='arena-braziers-as-original':
        e['text']="The texture and height maps show more braziers than the decor taken over from the original: two in the arena, about (938, 1000) and (938, 1048), four in the bays of the two walks, about (809, 1003), (809, 1044), (1192, 1003) and (1192, 1044), and some behind the inner walls of the halls, such as (639, 1006). The table does not list them as a difference, so they were not added."
        e['applies_to']={'box':[630,992,1200,1056]}
json.dump(d,open(p,'w'),indent=1)
