import json
P='out/handoff.json'; h=json.load(open(P))
for e in h:
    if e['id']=='river-end':
        e['text']=e['text'].replace(' The label stands just past its end.',' The name lies on the river, turned along it (labels-as-before).')
h+=[
{"id":"court-name-over-circle","for":["reviewer"],"applies_to":{"box":[755,1013,909,1081]},
 "text":"Huntsman's Court lies over court.circle on purpose: labels-as-before gives this place and says so. It replaces the place west of the pond from F011; the circle stays whole. The tip of the apostrophe touches the lower edge of Optistery's east half at about (895, 1019). The place is the editor's, so it is left; 3 px down would clear it. The walls that svgq.py labels names are crossed only by the corners of the text box, not by letters."},
{"id":"labels-given","for":["reviewer"],"applies_to":{"box":[125,310,1880,1715]},
 "text":"All 13 labels stand at the positions of labels-as-before, to the px. Meant by it: leaders over water and across several lines, the arrow of Windurst Walls over the end of its road, the arrows of West Sarutabaruta and the Residential Area some way past the end of theirs, Blacktea River across the grid line x 1344. The box of Odin's Gate reaches 1.6 px over the grid line y 576."},
{"id":"river-pond-colour","for":["reviewer"],"applies_to":{"feature":"water.blacktea"},
 "text":"The river is rm-f-pond by pond-green-water, which goes before S-03."}]
json.dump(h,open(P,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 238/1, round r0

A run for a regeneration ticket. No open findings; two remarks, both done. Nothing else in the decor was changed.

- pond-green-water: done. The Blacktea River (water.blacktea) is now rm-f-pond, like the two ponds; rm-f-water is used nowhere. Shapes and edges are as they were.
- labels-as-before: done. All 13 labels, their leaders and the exit arrows have the positions, types and wraps of the remark, with today's ids. The second arrow to the south (south.arrow) stays. Every leader's dot stands inside its gold building, clear of its lines. water-names.json was not used, as the remark goes before it.

Kept from earlier runs:
- F001: the West Sarutabaruta arrow starts north of the road's end and crosses nothing.
- F003: the Odin's Gate road has a wall on both sides.
- F004: no line runs through the Ensasa's Catalyst Shop label.
- F006: the south road and the arrow below it are there.
- F011: the circle in Huntsman's Court is there. The name now lies over it, as labels-as-before asks.

Unsure of:
- Huntsman's Court: the tip of the apostrophe touches the lower edge of Optistery's east half. I kept the given place; 3 px down would clear it.
- Odin's Gate: the tops of the tallest letters come right up to the grid line y 576. Kept as given.
- `svgq.py labels` still names three labels (Odin's Gate, Huntsman's Court, Blacktea River), all for the given places. `decor-check` names the two huts of the residential gate, which stand across the wall as on the game map.
- The last 80 px of the Blacktea River follow the game map, not the data.
""")
