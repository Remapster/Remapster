import json
h=json.load(open('out/handoff.json'));H={e['id']:e for e in h}
H['trees-fewer']['text']="The game map draws 36 narrow trees along the road; 21 stand here. The stencil is about four times as wide, and at the other 15 spots it would touch a field wall, a ledge or another tree. Some of the 21 stand up to about 40 px from their place; a few crowns lean over the soft edge of the road, no trunk does. tree.25, tree.30 and tree.32 made way for the new field walls (field-walls-added)."
H['brutus-field-label']['text']="Brutus's Field stands south of its field, about 13 px below the cliff, without a leader (F011). svgq.py labels notes 104 px to its anchor; the anchor lies inside the field. Where the game map prints the name, near (1190, 1201), it would cross four ledges; no clear spot in the field takes it in any size."
h.append({"id":"fountain-labels","for":["reviewer"],"applies_to":{"box":[225,1010,600,1400]},"text":"Fountain of Promises and Fountain of Partings stand where water-names.json has them, with its line breaks. Fountain of Partings is 14 px further south, as the grid line at y 1216 ran through it (N-05). Both keep a leader, though N-08 names ponds without one: they stand over 200 px from their ponds and the game map draws the leaders too. The leaders end on water, so svgq.py leaders reports no floor there."})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([
{"id":"F010","reply":"fixed","text":"The tree moved 2 px east and 10 px north. There are now about 4 px of ground between its trunk and the drawn road, and its crown is off the road too. 8 px straight east would have brought the crown within about 2 px of the cliff line and the trunk close to wall-tef3f7; here it keeps about 4 px from every line.","changed":["tree.16"]},
{"id":"F011","reply":"fixed","text":"The leader is gone and the label stands where it was.","changed":["field.brutus"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 91/0, round r0

No feedback from the editors. The work of the last run stays, except for the changes below.

## Changed for the ticket
- **Names of water:** Bastore Sea, Fountain of Promises and Fountain of Partings stand at the places of water-names.json, with its line breaks. Fountain of Partings is 14 px further south, because the grid line at y 1216 ran through it.
- **Sea:** it follows the cartographer's new coast, which now reaches the edge of the map in the west and the south, and goes on under the names to the edge. The preview shows colour all round Bastore Sea.

## Findings
- F010: tree.16 moved 2 px east and 10 px north, clear of the road and the cliff.
- F011: Brutus's Field has no leader any more; the label did not move.

## Changed for the new field walls (F009)
- tree.25 moved 21 px south-west, tree.32 and tree.30 3 to 4 px. The trees near the other new walls had room already.

## Kept from earlier runs
- F001, F003, F006, F007: nothing changed at those places, and the preview shows them as they were.

## What the checks still report
- `labels`: two exit names over water, see `labels-on-sea` in the handoff; Brutus's Field 104 px from its anchor, see `brutus-field-label`.
- `leaders`: the two fountain leaders end on ponds, which are not floor. Meant.
- `decor-check`: the keep's fill meets its own wall (meant); the road is as wide as the gate and touches one gate tower for 10 px.

## Unsure
- The fountain names keep their leaders, as on the game map, though N-08 names ponds without one. The names stand over 200 px from their ponds.
- The leaders of the fountains start about 20 px from their names, a little more than elsewhere.
- 15 trees of the game map are missing for want of room; a narrower stencil would fit them.
- The two small ponds have no name on the game map, so they have none here.
""")
