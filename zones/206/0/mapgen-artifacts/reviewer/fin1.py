import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"L-9":"rim whole along the foot of the slope; platform edge faint, floor plain","M-9":"rim goes on without a gap; clean"})
d['summary']="The map now shows the corridor where people arrive and the round chamber it leads to, with the way out to Fei'Yin in the west. Walls join, the shapes follow the heights, and nothing is left for a role to fix. Open is only F004, the reach data, which is for the editors."
d['changes']=[
{"id":"F001","status":"fixed","why":"The hall and its walls are gone. Corridor, rim and the three pillars follow the edge of the flat floor in the height map and join without a gap; the way past the exit ends before the gate."},
{"id":"F002","status":"fixed","why":"The arrow points west from the end of the way, the name stands left of its tip, clear of all lines, and gate-step is gone."},
{"id":"F003","status":"fixed","why":"beyond-gate and gate-east now name the east side as the map, and the handoffs about the hall are replaced. Keeping the trim's name is fine, as the wall ids hang on it."},
{"id":"F004","status":"open","why":"Not changed: walkable.geojson and reachable.geojson still hold only the hall west of the gate, so the 13 drops svgq.py finish lists all lie in the hall or at the gate, where nothing is drawn. For the editors; no role can fix it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of map 206/0, Qu'Bia Arena

The map now shows the right side of the exit: the corridor where people arrive and the round chamber. F001, F002 and F003 are fixed. F004, the reach data, stays open for the editors. Nothing new was raised.

## Routes

- From the arrival at (890, 1028) east to the round chamber, G-8 to L-8: open all the way, no line across. The two low steps and the platform read as floor to walk on.
- Round the platform inside the chamber, J-7 to M-9: the three pillars read as rock. Beside their tips the way goes over the platform's low edge, about 0.35 yalm.
- From the chamber west to Fei'Yin, J-8 to F-8: the way fades out, and arrow and name follow it.

## Checks

`svgq.py finish` lists 13 drops. All lie in the hall or at the gate, which are not drawn on purpose; they come from F004. Lint, reach, doors, labels and decor-check are clear. `reach` judges by the wrong floor (F004), so I checked the corridor and chamber by eye against the heights and, in r0, in the 3D view.

## Unsure

- There is no game map, and nobody tried this in the game. That the east side is the walked one rests on the arrival box, the direction of the zone line and the shut gate.
- The floor data has nothing for corridor and chamber, so unseen walls there cannot be ruled out until F004 is fixed.
- The ring and hexagons on the platform are the pattern of its floor. An editor may find them too much for a map without a game map.
""")
