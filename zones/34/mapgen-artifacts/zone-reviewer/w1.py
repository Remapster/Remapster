import json
o='out/'
json.dump({"format":"remapster-review-delta/1","summary":"Both findings are fixed, and nothing new turned up on the changed maps. 34/15 and 34/16 now show the shaft in the tower centres and the ring in the hexagon rooms the same way.","new":[],"changes":[
{"id":"F001","status":"fixed","why":"All five tower centres on 34/16 have four closed pit outlines (wall-116 to wall-135) over the open corners of the texture; platform, middle square and the four bridges stay floor. The outer edge lies 18 px from the centre, on 34/15 17 px: 1 px apart, which nobody sees."},
{"id":"F002","status":"fixed","why":"All five hexagon rooms on 34/15 have the ring, with the px, size and classes of 34/16, and it lies on the ring in the texture."}]},open(o+'review-delta.json','w'),indent=1)
open(o+'report.md','w').write("""# Zone review r1, zone 34

Both findings are fixed, and there are no new ones. The pit's outer edge is 1 px farther out on 34/16 than on 34/15; I left that.

## What I am still unsure of

- **Passages.** `passages.json` lists none. That the west and east corridors of 34/1 lead to the open corridors of 34/15 at (992,1280) and (1056,1280) is my reading of their shape, stairs and direction.
- **South end of the central corridor on 34/16, (1024,1146).** It is drawn closed, and the 3D view shows a door built into the wall there. It also looks like the counterpart of the north corridor of 34/1. If people come through that door, the end must be open.
- **North corridor of 34/1.** The exit to The Garden of Ru'Hmet lies just behind the hall's north door, at (1024,947). I could not tell whether anyone walks the corridor beyond it.
- **The pits on 34/16.** The game map shows plain floor there. They are drawn because the ground drops about 15 yalms, as on 34/15.

## Seen, not raised

- The alcoves beside the tower centres have cut corners on 34/15 and square ones on 34/16; hall corners have one slant on 34/15 and a step on 34/16.
- The doorways at (1024,800) and (736,960) are narrowed on 34/15 but not on 34/16, whose door list has no door at either.
""")
