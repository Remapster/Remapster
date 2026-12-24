import json
json.dump([
{"id":"exit-labels-by-leader","for":["reviewer"],"text":"Bibiki Bay and Labyrinth of Onzozo have a leader with a dot in their covered way instead of an exit arrow. For Bibiki Bay the leader comes from the sea into the beach mouth and crosses only the shore, no cliff (F007). The name stands on the sea because no land beside the way is wide enough for the exit type; the game map prints it at (440, 1243), where nothing leads to the way.","applies_to":{"box":[660,1210,860,1340]}},
{"id":"names-on-the-sea","for":["reviewer"],"text":"Mighoya Dunes, Khoonta Dunes and Kibubu Lighthouse stand on the sea because the game map prints them there; the beaches are too small for them.","applies_to":{"box":[870,840,1680,1330]}},
{"id":"sea-west-and-north-end","for":["reviewer"],"text":"The sea ends without a line west of x 570 below y 1420 and at x 1314 above y 523: the game map fades it out there, and the data has no coast.","applies_to":{"box":[560,1356,700,2048]}},
{"id":"no-trees","for":["reviewer"],"text":"The game map draws no trees, so none are drawn (L-07), though the texture and the logging points show that there are some.","applies_to":{"box":[600,660,1530,1230]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Buburimu Peninsula, map 118/0, r0

No feedback and no open findings for this round.

Drawn: the sea out to the edge of the map; the three roads of the game map, on the course the texture shows; the peaks in the mountain outlines and the one west of the hollow; the small rocks; Kibubu Lighthouse.
Named: the five exits, Outpost, Mighoya Dunes, Khoonta Dunes, Kibubu Lighthouse, Gugru Blue.

Kept from earlier runs:
- F001: every peak stands clear of its neighbours and of the cliff lines.
- F006: the lighthouse is a slim pointed rock in outline, no tower and no gold.
- F007: the leader of Bibiki Bay ends in the mouth of the covered way.

Unsure:
- Bibiki Bay stands on the sea, since no land beside its way is wide enough.
- Labyrinth of Onzozo stands some 150 px from its way, with a leader across the headland.
- The peaks are fewer than on the game map: more would touch each other or the cliff lines.
- Trees are left out, as the game map has none. The texture and the logging points show some.
- The west and north ends of the sea have no coast in the data and simply fade.
""")
