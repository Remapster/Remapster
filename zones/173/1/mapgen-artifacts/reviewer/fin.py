import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The ticket is done: the two west pits are closed lines with the brown pit fill right up to the line, with no arrow and no fill, edge or arrow of the decorator's. They carry data-pit, not the data-hole of the ticket, because W-12 names them as pits. The rest of the map is sound, all ways are open; one low finding on the colour of the spring cave's pools."
d["new"]=[{"role":"decorator","cell":"F-10/a4","box":[661,1277,749,1328],"ids":["water.spring-west","water.spring-south","water.spring-east"],"severity":"low","category":"design","title":"The spring cave's pools have the river colour, not the pond colour","text":"The three small pools in the spring cave are filled with rm-f-water, the colour of sea, lakes and rivers. S-03 gives ponds and springs the greener rm-f-pond. Right: these three shapes, water.spring-west, water.spring-south and water.spring-east, have the class rm-f-pond; their outlines and edges stay as they are. Also in: E-10."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of the run for ticket #365, map 173/1

The two west pits (A-9 to B-10) are as the ticket and the style guide want them: `ledge-2` and `ledge-3` are closed lines, filled brown right up to the line, with no red arrow and nothing of the decorator's left there. One new finding, low: the spring cave's pools have the river colour instead of the pond colour (S-03).

Unsure of:
- **data-pit instead of data-hole**: the ticket asks for `data-hole`. W-12 is newer and names two pits of this tunnel's main hall, so `data-pit` is right by the guide. That nobody can walk on at the bottom rests on the cartographer's 3D views; I did not look at the pits in 3D myself.
- **The pits' outlines**: they lie west of x 256, where this map has no height or texture picture. I held them against the game map only, which draws the same two shapes at the same places, the north one dark and the south one paler.
- **The pools' colour**: whether the other maps of the zone use the pond colour for the same cave cannot be seen from this folder.

Reports: lint, reach, labels, leaders and decor-check are clean. The doors report's `_4t0` is the giant clam and needs no opening. The drops report lists 77 spots without a line, as many as in the last review; I read the list but did not go to each spot.
""")
