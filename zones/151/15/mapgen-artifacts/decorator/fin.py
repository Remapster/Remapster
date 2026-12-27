import json
p="out/decor.svg"; s=open(p).read()
s=s.replace('x="1076" y="1079" width="112" height="40" transform="rotate(-90 1120 1100)"','x="1075" y="1075" width="112" height="40" transform="rotate(-90 1119 1096)"')
open(p,"w").write(s)
json.dump([{"id":"F001","reply":"fixed","text":"The statue is centred at (1056, 1190). The closed south end of the dais is now at y 1194, not 1195: with the line widths of today a line at 1195 would touch the room's wall at y 1197. The statue's radius went from 2.5 to 2 px, so that it stays clear of the dais line.","changed":["shrine-statue","shrine-dais"]}],open("out/replies.json","w"),indent=1)
h=[
{"id":"pool-not-on-gamemap","for":["reviewer"],"text":"The pool in the big hall, its four posts, the shrine statue with its dais, the stairs and the one-way drop are not on the game's map. They come from the brief, the texture map, the height map and the 3D view. The pool is almost black in the texture; it has the pond colour as a basin inside the floor (S-03, S-04).","applies_to":{"box":[1000,1064,1128,1200]}},
{"id":"exit-at-road-end","for":["reviewer"],"text":"The Altar Room arrow starts 8 px past the end of the drawn road at x 839, not at the zone line at x 887 (E-05).","applies_to":{"box":[520,1224,888,1276]}},
{"id":"trapdoor-unnamed","for":["reviewer"],"text":"The trapdoor room has no label and no sign: the game's map prints no name for it (R-07).","applies_to":{"box":[1168,1036,1200,1076]}},
{"id":"stairs-from-heights","for":["reviewer"],"text":"The stairs in the north and the east corridor are real steps of about 0.7 yalm, one every 4.7 px, in the height map and the 3D view; from above the texture hardly shows them. They are drawn one line per 5 px, with gaps at the flat landings. The slope south of the one-way drop, y 1108 to 1144, is even and has no steps: a ramp, left plain.","applies_to":{"box":[960,664,1256,1384]}},
{"id":"one-way-arrow-width","for":["reviewer"],"text":"The one-way arrow has the stencil's own size, but the corridor is only 12 px wide, so its soft border pales the walls beside it. It stands 1 px west and 4 px north of the middle of the drop, so that its head lies in the wide part of the corridor and its shaft between the walls.","applies_to":{"box":[1104,1034,1136,1136]}}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Castle Oztroja, map 151/15, round r0

No remarks from the editors. One finding, F001, and the ticket: bring the map to the style guide of today.

- F001: fixed. The statue stands at (1056, 1190), the dais ends at y 1194 (1195 would touch the wall's line).
- Stairs: new, in the north corridor and the low east corridor. The height map and the 3D view show real steps there.
- One-way drop: the red arrow of the style guide in place of the old small triangle. The old red line is gone; the cartographer's ledge line marks the edge.
- Pool: pond colour and a thin edge.
- Exit: the Altar Room arrow and name moved to the new, shorter end of the road.
- No other names: the game's map prints only the zone title.

Unsure:
- The one-way arrow is large for a corridor 12 px wide; its soft border pales the walls beside it. A smaller arrow would need a decision by the editors.
- The pool: the data calls it water, but it looks nearly black in the texture, and the game's map shows plain floor.
""")
