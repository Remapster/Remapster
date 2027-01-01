import json
p='out/handoff.json';h={e['id']:e for e in json.load(open(p))}
h['connected']['text']="svgq reach finds no exit with an id to start from and calls the whole drawn floor one island. All halls, chambers and corridors join, down to the sills of the lift shaft."
h['corridor-width']['text']="By the remark corridors-as-wide-as-map-1 the corridors are 14 px wide and the chambers 48 px across, along their walls. The sloping skirting outside them, about 2 px on each side, is left out, so the long strips the brief lists as floor behind a door are not drawn: they are no rooms. Doorways and hall mouths are 12 px, so the wall steps in by 1 px on each side there. The outlines of the diamond halls are kept; their slanted walls only run on 2 px to meet the narrower corridors."
e=h.pop('east-gate');e['id']='east-exit';e['for']=['decorator','reviewer'];e['applies_to']={'box':[1575,1030,1630,1075]}
e['text']="The way through the east hall's east wall is the exit to Woh Gates in the brief. It was open in the drawing this run started from and stays open; only its width changed, to 14 px (y 1045 to 1059), from the hall to the end of the short way past the exit."
h['east-exit']=e
h['west-door-recess']={"id":"west-door-recess","for":["decorator","reviewer"],"applies_to":{"box":[507,1019,523,1085]},"text":"F003: the west hall's west wall steps out to x 514 from y 1021 to 1083, with floor in it. The doorway, 12 px wide, moved with the wall and now lies at x 509 to 514. The walkable data stops at x 521; the floor in the recess is from the texture map and the game map."}
json.dump(list(h.values()),open(p,'w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":"The wall steps out to x 514 on both sides of the west door, with slanted corners from (521,1021) to (514,1027) and from (514,1077) to (521,1083), and floor in it. The doorway moved west with the wall, to x 509 to 514, and is still 12 px wide. walls.svg was not in my folder, so I took the shape from the texture map, not from wall-t67f1f and wall-ta0610 themselves.","changed":["wall-t5c991","wall-t36855","floor-7","floor-21","wall-tfb7e8"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer's report, map 274/2, round r0 (regeneration ticket of 2026-12-31)

## Remarks

- **corridors-as-wide-as-map-1**: done. All corridors are 14 px wide on the same middle line, and all 33 chambers are 48 px across (floor-13 to floor-25). In F-4 the walls are now at y 469 and 483. The short way past the exit in L-8 is 14 px wide too. Doorways stay 12 px.
- **ticket-2026-12-31**
  1. Corridors and chambers: done, as above.
  2. The name "Ra'Kaznar Inner Court" at the Elevator in I-8: the decorator's, not done here.
  3. The recess at the west hall's west door: done, see F003.

## Finding

- **F003**: fixed. The wall steps out to x 514 from y 1021 to 1083, with floor in it. The doorway moved west with it and is still 12 px wide.

## Good to know

- The outlines of the halls, the diamond halls and the lift platforms are as before, but for the recess. At the diamond halls the slanted walls run on 2 px to meet the narrower corridors.
- At each doorway the wall steps in by 1 px on each side, from 14 to 12 px.
- Checks: no loose ends, all floor in one piece, no door shut. `svgq finish` still names three lift and gate boxes and 35 small drops. The tallest, at the crosses in the diamond halls, are meant to have no line.

## Kept from the last run

- A wall with one door parts each of the four inner halls; the game map leaves it out.
- The wall masses in the middle of the hall walls are drawn, as people walk round them.
- No line stands round the red crosses in the diamond halls: people walk across.

## Unsure

- `walls.svg`, the traced lines, was not in the folder. I worked from the drawing, the texture map and the walkable floor, and could not compare with the traced lines.
- I did not see 274/1; its measures are taken from the remark.
- The walkable floor stops at x 521, so nobody walks in the new recess.
""")
