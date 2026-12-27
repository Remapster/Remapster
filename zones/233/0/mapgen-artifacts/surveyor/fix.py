import json
p='out/handoff.json';d=json.load(open(p))
for e in d:
    if e['id']=='ceilings-not-floor':
        e['id']='removed-over-floor'
        e['text']="The cover's list, 'Floor no picture shows', has six patches. Four, 8.5 to 12.2 yalms high, are the ceilings or roofs over the two Knights' Quarters and the two princes' rooms. Two are the galleries along the west and east walls of the Great Hall, 5.6 yalms high: nobody reaches them, they lie over walkable floor and the game map does not mark them, so they are removed and have no trim."
        e['applies_to']={"box":[233,213,305,302]}
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
s=s.replace('has six patches, all ceilings or roofs nobody reaches.',"has six patches nobody reaches: four ceilings or roofs, and the two galleries along the side walls of the Great Hall.")
s=s.replace('## Unsure\n',"## Unsure\n- The galleries of the Great Hall (5.6 yalms up, 2 to 3 yalms wide) are in no trim. They hide walkable floor, and I see no sign of them on the game map.\n")
open(p,'w').write(s)
