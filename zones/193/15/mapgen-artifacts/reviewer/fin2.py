import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The four rock columns of ticket-2026-12-31 have closed outlines at the right places, clear of the walls, and the older columns are all still there. All tunnels, halls, the six passages and the exit are open and joined, and the climbs to 193/1 now get lighter. One low finding: ten more free columns of nearly the same size as outlined ones have no outline."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['new']=[{"role":"cartographer","cell":"G-8/a1","box":[837,968,849,978],"ids":["floor-2"],"severity":"low","category":"missing",
"title":"Ten free rock columns of about 10 by 8 px have no outline",
"text":"The column at (843, 973) is about 10 by 8 px on the height map, stands free in the hall and has no outline. Nine more like it, about 8 to 10 px across: (825, 1290), (811, 1326), (818, 1355), (875, 1361), (1077, 1075), (1096, 1290), (1109, 1326), (1102, 1355) and (1067, 1361). The map outlines columns whose drawn shape is only about 7 by 6 px, such as wall-12 and wall-14, so a player would take these ten spots for open floor. W-08 asks for a closed outline from about 10 px across, and these lie at that limit, so it is a blemish and not a clear break of the rule. Right would be one closed outline with bare paper inside round each of the ten, as wall-16 has; if an editor answers the handoff more-columns otherwise, that counts. The red arrows stay where they are. The 19 columns already drawn stay. Also in: F-10, F-11, G-11, H-9, H-11, I-10, I-11."}]
d['changes']=[{"id":"F002","status":"fixed","why":"The tone group in map.svg is filled now: the floor gets lighter up the climbs, and is clearly lighter at (928, 512), (960, 800) and (1184, 704) than in the halls."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 193/15, Ordelle's Caves (regeneration ticket of 2026-12-31)

All 39 cells were looked at. The four columns of ticket-2026-12-31 are drawn: wall-16 (854, 992), wall-17 (1065, 1056), wall-18 (800, 1367) and wall-19 (1119, 1367). Each is closed, has bare paper inside and stands clear of the wall, as on the height map. The 15 older columns are still there. One new finding, low, for the cartographer. F002 (height tone) is fixed.

## Unsure

- **Ten more columns (G-8 and seven other cells), low.** They are about 8 to 10 px across, at the limit of W-08, and the ticket does not name them. The cartographer asks the editors about them in the handoff more-columns. I raised them because the map outlines columns of about that size. An editor may decide otherwise.

## Routes

- La Theine Plateau to the crossing chamber: K-3, K-4, J-4, J-5, I-5. Open all the way.
- Crossing chamber to 193/1 at (928, 512): I-5, H-5, G-5, H-5, H-4, G-4. Open, stairs at the bends, lighter to the top.
- Crossing chamber to 193/1 at (960, 800): I-5, I-6, H-6, G-6. Open.
- 193/1 at (1184, 704) to the small hall and the upper west hall: I-5, I-6, J-6, J-7, I-7, H-7, G-7. Open. It ends just below the crossing chamber without joining it, as on the game map.
- Upper west hall to the middle hall, its side chamber and 193/1 at (1056, 1152): G-8, H-8, I-8, H-9. Open. The chamber is reached only by the curved way from the north-east.
- Upper west hall to the west hall: F-8, F-9, F-10. Open; ends at the foot of the ledge.
- Middle hall to the east hall: I-9, I-10. Open; ends at the foot of the ledge.
- 193/2 at (1152, 1440) into the south of the east hall and down the ledge: I-11, H-11, H-10. The red arrow shows that it goes north only.
- 193/14 at (704, 1504) into the south of the west hall and down the ledge: F-12, F-11, G-11, G-10. Both mouths are open, as tried in the game (F001). The short southern end is closed by rock.

## Looked at and left

- The drops check lists 20 spots with no line, all 1.3 yalm or less. I did not measure them one by one; in the pictures I saw none across a way.
- The drops of stops.geojson all lie on the two drawn ledges.
- I-14 is empty because the game map has only its title banner there.
- The side chamber of the middle hall lies apart from the way next to it in the data, so the crossing lines of the game map are rightly not drawn.
""")
