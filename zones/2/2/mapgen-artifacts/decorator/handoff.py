import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='river-ends-fade':
        e['applies_to']['box']=[1096,748,1336,1244]
        e['text']=("The river fades out at both ends, as on the game map, with no line across. In the north it ends with the shores, at y 752 in the west and y 762 in the east. In the south it runs to y 1240, as both shores do; past y 1184 there is no measured water on this map. The fade there starts at about y 1180.")
h.append({"id":"river-follows-shores","for":["reviewer"],"applies_to":{"box":[1004,748,1336,1244]},
 "text":"Remark river-course-water: the river's edge is the cartographer's shore lines, point for point, so where nobody can walk it lies up to about 10 px off the texture on purpose. The bends left in the east shore, (1138, 1003) to (1262, 1114), are those of the game map. The drawing of 2/1 is not in this sandbox, so whether both maps fit at the passage has to be checked with the two side by side."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Carpenters' Landing, map 2/2: decorator, r0

## Remarks

- **river-course-water**: done on this map. The river is drawn anew along the cartographer's new shores, with the same points, so no gap or overlap shows. In the south it now runs to y 1240, as both shores do (it was 1220). In the north it ends where the game map ends it. The fit with 2/1 is not checked: see below.

There were no open findings.

## Kept from the last run

- **Northern San d'Oria** and its arrow, and **North Landing** with its leader. Both are still clear of all lines.
- The game map shows no other landmark, tree, hill or name here, so nothing else was added.

## Unsure

- **Fit with 2/1**: the drawing of 2/1 is not in my folder. I followed the cartographer's shores past y 1184 and could not compare the two maps.
- **East shore**: between about (1138, 1003) and (1262, 1114) it still bends in a few soft steps. The game map has the same bends, so I took them as meant. The line is the cartographer's.
- **Ferry**: the data has a ferry's decks at the dock, but no feedback names a ship, so none is drawn.
- **Logs beside the dock**: left out. They are too small to read, and the game map does not show them.
""")
