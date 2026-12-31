import json
p='out/handoff.json'; h=json.load(open(p))
e=next(e for e in h if e['id']=='behind-portals-left-off')
e['text']+=" The brief's six markers map_hh, map_ii, map_jj and map_kk lie there too, at (865,912), (1185,1147), (1122,1147), (1140,932), (930,912) and (1140,867): that they have no floor under them is meant."
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Map 9/8

## This run: the corridors end at their portals

- **Left off**: the three groups of rooms behind the coloured portals, with their corridor loops (north and north-east, east and south-east, west and north-west): floor, walls and groups.
- **Corridors**: floor and both side walls run up to the portal and end there, with no line across: north at y 928, east at x 1120, west at x 928.
- **Fade**: behind each portal lies a piece of floor 48 px long and as wide as the corridor, on the context layer with `data-covered="no"`. In the preview all three fade out with solid sides.
- **Unchanged**: the round hall, the south rooms, and the way to Beaucedine Glacier.

## Remarks

- `corridors-fade-behind-portals`: done as written, with its numbers. The coloured waves are the decorator's.
- `narrow-doorways`: still followed in the south rooms, where the doorway at (1030,1184) is 10 px wide. The other doorways it named lay behind the portals and are gone; so is the last report's question about the far doorways of the loops.

No findings to answer.

## Left out or moved on purpose

- The game map draws the rooms and loops behind the portals; this map no longer does, by the remark.
- Two traced lines stop 6 px short of their portal (north side of the east corridor, south side of the west one). They are drawn to the portal, as the surveyor's note says.
- Hall pillars, steps of 0.25 yalm, and the staircase past the zone line.
- The traced corner past the exit (`wall-t3570a`) and a pillar (`wall-tcb648`) are not drawn.

## Unsure

- Six markers of the brief (map_hh, map_ii, map_jj, map_kk) lie in the rooms left off, so they have no floor under them now. I take that as meant.
- The hall's four wall pieces keep their old ids (`wall-t1dcb0`, `wall-t7c014`, `wall-t7a40b`, `wall-t86f18`), though the new trace names these lines differently. They lie along the new lines.
- The 3 px wall line takes about 3 px off the narrow doorway's clear opening on the finished map.
''')
