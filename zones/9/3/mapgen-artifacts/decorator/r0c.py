import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='neck-shade']
h.append({"id":"neck-shade","for":["reviewer","cartographer"],"applies_to":{"box":[838,838,1210,1210]},
"text":"In the preview a soft brown shade lies on the floor at the four closed necks: (864,1024), (1056,896), (1152,1056) and (992,1152), strongest at the north and east one. It is compose's shadow for a drop (shading.gen.drops), not decor. The height map shows the necks and the rooms before them level at 0, so by the data there is no ledge to show there. It lies only at the four gaps closed by the remark elevator-rooms-one-door. Likely cause, not proven: the lift rooms have no floor in the height data, so compose takes another height for them. The wall lines are right and stay; the shade needs a look in compose or in the marks of the drawing."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Map 9/3, round 0 of the regeneration of 2026-12-31

No remarks and no open findings for the decorator. The change on master is the remark elevator-rooms-one-door: the second doorway of each of the four lift rooms is now a wall line.

- decor.svg and labels.json are unchanged. The closed doorways touch no stair, label or arrow.
- Looked at the whole preview beside the game map, and the rooms beside texture and heights. The checks of labels, leaders and decor pass.
- Closed necks: nothing added there, no arrow and no bar, as the cartographer's handoff asks.
- As before: four labels "Elevator" beside plain platforms (E-10), two flights of stairs in the entrance corridor (F-08), the exit to Beaucedine Glacier. The brief lists no water. The holes are compose's to fill (W-11).

## Unsure

- compose lays a soft shade, as below a ledge, on the floor at the four closed necks, though the floor there is level. It is not in my files; see neck-shade in handoff.json.
- Hole or pit: the cartographer asks whether an unseen plate keeps people from dropping into the round shaft. If it does, the fill changes (W-12). Nothing of mine depends on it.
- 9/4, 9/13 and 9/15 may still say "Lift". Their drawings are not in this folder, so this was not checked.
''')
