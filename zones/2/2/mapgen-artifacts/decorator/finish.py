import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='river-follows-shores':
        e['text']=("Remark river-course-water: the river's edge is the cartographer's shore lines, point for point, so where nobody can walk it lies off the texture on purpose, mostly up to about 10 px (more at the south end, see south-west-shore-end). The bends left in the east shore, (1138, 1003) to (1262, 1114), are those of the game map. The drawing of 2/1 is not in this sandbox, so whether both maps fit at the passage has to be checked with the two side by side.")
h=[e for e in h if e['id']!='south-west-shore-end']
h.append({"id":"south-west-shore-end","for":["cartographer","reviewer"],"applies_to":{"box":[1240,1205,1335,1244]},
"text":"Check this end against 2/1. In the 3D view of the whole zone the west shore turns east at about (1264, 1227) and reaches about x 1295 at y 1240; wall-tbeb37 ends at (1264, 1240), as on the game map. That is about 30 px apart, read by eye from the picture. The east shore agrees, at about x 1327. If 2/1 has its west shore near x 1295 there, the two maps do not meet; the water follows whatever shore is drawn."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Carpenters' Landing, map 2/2: decorator, r0

## Remarks

- **river-course-water**: followed on this map; the fit with 2/1 is still open. The river from the last run already has the same points as the cartographer's present shores (all 119 compared), so its shape is unchanged. It fades out at both ends, at y 752 to 762 in the north and y 1240 in the south.

There were no open findings.

## Changed this round

- Two groups in decor.svg now have the drawing's names: "West shore" and "East shore". Nothing changes on the map.

## Kept from the last run

- **Northern San d'Oria** with its arrow, and **North Landing** with its leader. The label, leader and decor checks are clean.
- The game map shows no other landmark, tree, hill or name here, so nothing was added.

## Unsure

- **Fit with 2/1**: the drawing of 2/1 is not in my folder. In the 3D view of the zone the east shore agrees with ours. The west shore there lies at about x 1295 at y 1240, and ours, which follows the game map, ends at x 1264. The 30 px are read by eye. The two maps have to be compared side by side; it is in the handoff.
- **East shore**: it still bends in a few soft steps between about (1138, 1003) and (1262, 1114). The game map has the same bends, so I took them as meant.
- **Ferry**: the data has a ferry's decks at the dock, but no feedback names a ship, so none is drawn.
- **Logs beside the dock**: left out. They are too small to read, and the game map does not show them.
""")
