import json
p='out/decor.svg'; s=open(p).read()
assert s.count('class="rm-f-water rm-s-water_edge"')==2
open(p,'w').write(s.replace('class="rm-f-water rm-s-water_edge"','class="rm-f-pond rm-s-water_edge"'))
json.dump([{"id":"F006","reply":"fixed","text":"Both streams now have the pond fill rm-f-pond, as on 65/1. The shapes and the edge class rm-s-water_edge are unchanged. The zone review had asked for this before round r2, and I missed it then.","changed":["water.stream-west","water.stream-east"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Mamook, map 65/3, round r3

There is no feedback. One finding, answered in replies.json.

- F006, fixed: both streams have the green of ponds, as on 65/1. The shapes and the thin edge are unchanged. This was asked for before round r2 and missed then.

## Unsure
- The fronts of the houses still look a little thick, until the cartographer takes out the old front walls (F012).
- In 3D the stream beds look like mud, and the game map shows no water. They are drawn to match 65/1.
- The one-way arrow is still too large for its place (F001, for the editors), and the drop is not tried in the game.
''')
