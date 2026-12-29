import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"closed-door-545","for":["surveyor","decorator","reviewer"],"meant":True,
 "applies_to":{"box":[1000,680,1050,750]},
 "text":"The way south from the north corridor ends at a plain wall at the door _545, v 686, by the remark behind-door-545: players never get behind that door. The data has floor and a passage to map 15 behind it; both are left out on purpose, so reach and doors name them. No opening, no door symbol, nothing past the wall. The other passage to map 15, at (768, 1088), stays open."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Lower Delkfutt's Tower, 184/1: round r0 of the run for the regeneration ticket

## This round
- behind-door-545: done. The way south from the north corridor is now the niche of the game map, v 655 to 686, closed by a wall from (1009, 686) to (1039, 686). The floor and walls behind the door _545 and the short way past the passage at (1024, 703) are gone. The other passage to map 15, at (768, 1088), is open as before.
- Nothing else changed.
- `reach` and `doors` name the closed passage and door. That is meant, and the handoff closed-door-545 says so.

## Drawn
- One ground floor with built walls. The halls are circles of 54 px radius on a 64 px grid, in the data and here. The corridors are ruled straight with their cut corners.
- Both spiral stairs on level 1, from their foot on the east side to their top at u 704, with the open well inside.
- The west corridor's way on below the south-west stairs, dashed.
- The stairs down to map 15, which the game map shows only as a notch. The door there, _544, has its true width.
- The four grated pits as closed outlines, for the decorator's water.

## Left out or moved on purpose
- Everything behind the door _545, by the remark behind-door-545.
- The half columns along the walls (3 to 5 px).
- The strokes of the vault over the basement stairs, and the remains of the cuts inside the two rings.
- The game map's line across the foot of each spiral and the ring's quarter beside it: the data has open floor there.
- The faint outer outline of the tower.

## Unsure
- The niche is 30 px wide, as in the data and the remark. The game map draws it about 20 px wide.
- Map 184/15 has the other side of the closed door. I cannot see that map from here, so whether it leaves its side out too is for its own run.
- compose turns the arcs of the longer walls into short straight pieces. It shows when zoomed in; the drawing itself has true arcs.
''')
