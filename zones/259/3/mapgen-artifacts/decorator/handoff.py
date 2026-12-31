import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id']!='stairs-stop-short']
h.append({"applies_to":{"box":[920,880,1008,912]},"for":["reviewer"],"id":"north-stairs-left-out","meant":True,
"text":"The corridor of the north chamber ends at the wall line at x 928, and no stairs, name or arrow stand there, as north-stairs-out asks. The game map draws a small closed box from x 928 to 960 and the 3D view shows a flight going up east: both are left out on purpose. This replaces the stairs approved in F003 and the open end of F004."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
