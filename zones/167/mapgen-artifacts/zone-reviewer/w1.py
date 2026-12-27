import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The three maps now look as if one hand drew them: the cross walls with a narrow doorway are on all three. The stairs between 167/16 and 167/17 still line up and are open on both. Nothing new.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"All 26 cross walls stand on 167/16, each from the correct side wall. Six in the two wide halls show both sides, the 20 in the narrow corridors the long side only, as the finding allows. Every doorway is open, and they look like those of 167/17."},
{"id":"F002","status":"fixed","why":"The gate wall stands at y 784 with two short lines, open between, the same as at y 1007. The way to Chateau d'Oraguille is open."}]},
open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 167

Both findings are fixed, and there are no new ones.

What I am unsure of:

- **Cross walls in the narrow corridors of 167/16.** They are now 20 short stubs on one side of a 12 px corridor. They are true to the data, but at full map size they are small, and the game map has none. If the editors find them too busy, they should go from all three maps alike.
- **The brown pits on 167/16.** In the 3D view the lower walls of the basins are darker up to a level line, as if water stood in them. The game map draws no water there, so I raised nothing.
- **The trap doors.** I checked by position only that they lie over drawn rooms, and did not follow those in the corridors of 167/16 one by one. The style guide has them as plain floor, so the maps do not show these ways down.
""")
