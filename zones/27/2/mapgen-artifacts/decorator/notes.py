import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] in('no-names','no-water')]
h[0]['text']="The game map prints no name except the zone title, and the brief lists no exit to another zone, only passages to maps 1 and 3, which get no label. So labels.json is empty on purpose."
h+=[{"for":["reviewer"],"id":"climb-arrows","text":"The six ladders between a hall at 0 yalm and a tunnel at 6 now have the red two-way arrow (E-09) across ledge-28 to ledge-33, at size 0.4 because the openings are about 15 px wide. The brown ladder marks there are gone. stops.geojson calls these places drops with no way back; its walker knows no ladders, and the 3D view shows one at each of the six."},
{"for":["reviewer"],"id":"ladder-marks","text":"Three small brown ladder marks stay, at the end of the narrow stubs at C-8, E-8 and M-8; they are not on the game map. The ladder there goes up a shaft and out of this map, so there is no ledge and no second level here for a two-way arrow to cross. No rule covers this mark."},
{"for":["reviewer"],"id":"stubs-lead-up","text":"The stubs at E-8 and M-8 are open, as passages to map 27/3. The one at C-8 is closed: the brief lists no way there, and in 3D its shaft has the same ladder but goes up into black, with nothing of the zone above it. Where it leads is not known."},
{"for":["reviewer"],"id":"arrivals-no-arrow","text":"The brief marks (1026,894) in H-7 and (1280,1150) in J-9 as places where people only arrive from map 27/3, at the foot of a drop. They get no arrow: they lie in the middle of a room with no edge or mouth to cross, and E-09 puts the arrow on the map people leave from."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 27/2, round r0

There were no findings and no remarks for the decorator. The run follows the cartographer's six new ledge lines and two opened stubs.

**Changed**
- The six ladders between a hall and a tunnel 6 yalm higher (G-6, I-6, K-5, C-9, G-10, K-10) now have the small red two-way arrow across the new ledge, in place of the brown ladder mark. E-09 asks for it.

**Kept**
- Three short flights at C-8, E-8 and M-8 with their low side walls, and six flights into the channels.
- The ladder marks in the three narrow stubs. These ladders leave the map, so there is no ledge for an arrow.

**Left out**
- Labels: the game map prints only the title, and there are no exits to other zones.
- Water: the channels and pits are dry in 3D and plain ground on the game map.
- Arrows at the two places where people drop in from map 3 (H-7, J-9).

**Unsure**
- Whether the editors want the three ladder marks: no rule or stencil covers them.
- Where the ladder at C-8 leads: its shaft goes up into black in 3D, and the data lists no passage.
''')
