import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='data-shows-past-portals']
h.append({"id":"data-shows-past-portals","for":["surveyor","decorator","reviewer"],"applies_to":{"box":[832,832,1216,1460]},
"text":"The texture map and walkable.geojson of this run still show the floor past the three portals (the hall and the east loop), although the brief says trim halls takes it away, and there is no walls.svg. The drawing leaves that floor out on purpose, as remarks north-rooms-only and corridors-fade-behind-portals ask; it is no missing floor."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
s+="""
## Unsure
- The texture map and the walkable floor of this run still show the hall and the east loop past the portals, although the brief says the trim takes them away. The drawing follows the remarks and leaves them out. The surveyor's files may need a look.
"""
open(p,'w').write(s)
