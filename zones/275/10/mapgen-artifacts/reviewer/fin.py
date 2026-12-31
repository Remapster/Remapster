import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The hall piers and the brown lift shaft that the new remarks ask for are drawn as asked, and nothing else is lost. The walls join, and all five ways to the other maps are open and fade out. Only the ragged shade changes on the ramps are left, for compose."
d['remarks']={"cartographer:wall-blocks-in-halls":"followed: all eight points have their tips at the given px, the floor follows them, and the doorways are open","cartographer:lift-shaft-pit":"followed: wall-1 is one closed square, 1201,1173 to 1351,1323, filled brown to its line; floor-11 is gone and the corridor ends on its north edge","reviewer:lift-shaft-pit":"followed: the closed end and the brown square are taken as wanted and not raised"}
d['new']=[]
d['changes']=[{"id":"F002","status":"open","why":"The lobed shade edges are still there at 1403,992, 1147,992 and 1276,1120, and faintly near 828,1120. At 764,866 in F-7 the change is now soft and hardly shows."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 275/10

All three new remarks are followed. Nothing new is raised. F002 (low, for compose) is still open.

## Routes

- 275/0 (E-10) to the south hall and 275/13 (F-11), by F-10: open all the way, both ends fade.
- South hall to the north hall, by F-9, F-8, F-7, F-6: open; the north hall is a dead end, a closed room on the game map too.
- Round the four octagons, by F-7, G-7, G-8, F-8: a full ring.
- South-east octagon to the middle hall, by G-8, H-8: open. From its south half to 275/13 (H-9): open, fades.
- Middle hall, south half to north half and 275/11 (H-7), by the gap at door _7m2: narrow, but reads as a doorway.
- Middle hall to the east hall and 275/12 (K-8), by I-7, I-8, J-8: open, fades at the end.
- East hall to the lift shaft (J-9): the way ends at a line with the brown pit behind it, and reads as a dead end. Wanted by the remark lift-shaft-pit.

## What I am unsure of

- **The lift shaft's size and place.** I checked them against the remark, not against the data: this map's data shows no floor or height there.
- **The dark red cross in the east hall** is plain floor on the map, as the data has walkable floor across it. I did not test it in the game.

## Judged and left as they are

- `finish` is not OK on doors and drops. _pmh lies at the closed end by the pit, on purpose; _7mw lies in an open way. The drops I looked at in its list are pillars and door frames; `stops.geojson` adds the tops of the hall walls.
- `walls.svg` was not in the sandbox, so I judged the piers by the walkable floor and its barriers, which show them at the same places.
""")
