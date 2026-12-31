import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='tunnel-step']
h.insert(1,{"id":"tunnel-step","for":["decorator","reviewer"],"applies_to":{"box":[1360,1072,1392,1100]},
"text":"ledge-2 is a drop, not a wall across the way (remark tunnel-step-ledge). The west side is the high one, about 36.7 yalms, the east side about 34.6. The remark says it was tried in the game: people get down to the east and never back up. So a red one-way arrow (E-09) belongs across it, from west to east. The tunnel is only about 14 px wide here, so the arrow must be small. The game map draws the way open. With ledge-1 it makes a loop: from the crossing over ledge-1 down into the middle chamber, and back to the crossing over ledge-2."})
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','w').write('''# Report, 197/15 Crawlers' Nest, r0 of the regeneration

## Remarks
- **tunnel-step-ledge**: done. ledge-2 runs across the tunnel at K-8 from the wall corner (1370,1080) over (1373,1086) to the south wall at (1374,1094). The end is 1 px east of the place in the remark, because the wall line runs there. The height map shows the step over the whole width, about 36.7 to 34.6 yalms, and the 3D view shows a sheer rock face. The floor is whole on both sides.

No findings were open for this role. F001, on the arrow at ledge-1, is for compose and the editors.

## Changed
- ledge-2 is new. The south wall (wall-t0d6e2) and floor-1 got one more point where it ends; their shape is the same. Nothing else in the drawing changed.
- The handoff has a new entry, tunnel-step: the ledge needs a red one-way arrow from west to east.

## Kept from the last run, on purpose
- The holes and shelves high in the chamber walls have no floor. The wall of the middle chamber runs past the rock shelf at (1248,1110).
- Small nooks in the walls are left out, and the wall runs behind the mounds at the edge of the north and south-east chambers.
- The five boulders stay as closed outlines with bare paper inside, as the dungeon page of the style guide now asks for this map.
- `svgq finish` still lists 35 drops with no line beside the walls, up to 3 yalms high and up to about 4 yalms long. The last run took those it looked at for the sloping foot of the rock. They were not looked at one by one again.

## Unsure
- Whether people can get back up at the lip at (1230,1106), ledge-1. That is read from the heights, not tried in the game.
- `stops.geojson` says there is a way back up near the step at K-8. The try in the game that the remark reports says not, and the drawing follows the remark.
- The way past the exit bends east as in the data; the game map ends it going north.
''')
