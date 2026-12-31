import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='bridge-leader':
        e['text']+=" Since the shaft is a brown pit (W-12), the leader also runs over the brown of the east pit, and is still readable there. svgq leaders reports it as running along wall-42 too: I read that as its two slanted crossings of that outline added up, as it runs beside no line in the preview."
h.append({"id":"no-teleport-names","for":["reviewer"],"applies_to":{"box":[1018,1085,1161,1218]},
 "text":"N-02 asks for no new name here: the brief, exits.json and the markers list no teleport and no Elevator to another zone. The only ways to other zones are the four roads, which have their names. The ramp and the stairs in the shaft lead to maps 26/3 and 26/1 of this zone, and passages get no name (E-04)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','a').write('''
# Regeneration run of 2026-12-31, r0

There were no remarks and no findings. decor.svg and labels.json are unchanged.

- W-12: the shaft on both sides of Breakaway Bridge is now two brown pits, by the cartographer. The five treads of the stairs up to map 26/1 still end at the new pit line, and none lies on the brown.
- N-02: the data has no teleport and no Elevator to another zone on this map, so no name was added.
- Unsure: the leader of Breakaway Bridge now runs over the brown of the east pit. It is readable, and it follows the game map, so it stays.
- What the earlier rounds list as unsure still holds.
''')
