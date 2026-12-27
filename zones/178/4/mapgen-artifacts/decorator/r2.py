import json,re
p='out/handoff.json';h=json.load(open(p))
for e in h:
  if e['id']=='dais-stairs-na': e['text']=re.sub(r' F001 calls it.*',' See F001, accepted.',e['text'])
json.dump(h,open(p,'w'),indent=1)
p='out/report.md';t=open(p).read()
i=t.index('## The map');j=t.index('## Unsure')
open(p,'w').write("""# Decorator, map 178/4, round r2

No open findings. The floorplan changed: the 24 small side rooms now have eight sides (F003). None of the decor touches them, so nothing of mine changed.

- **F001**: refused in r1, and the reviewer agreed. The stair lines stay.
- **F002**: fixed in r1. The standing stones stay out.

"""+t[i:j]+"""## Unsure

- Nothing on this map. If the platforms on the other maps of the zone are the same model, they need the same stair lines (Z-01).
""")
