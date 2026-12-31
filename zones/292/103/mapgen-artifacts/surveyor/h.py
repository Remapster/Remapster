import json
edge="(123,134) (186,153) (195,149) (258,151) (279,147) (323,123) (349,107) (395,148) (384,182) (372,222) (366,229) (365,374) (206,368) (192,352) (142,316) (143,229) (138,218) (128,204) (112,187)"
H=[
{"id":"unseen-rim","for":["cartographer","reviewer"],"text":"The wall preview has no line at all, also with reach_yalm 8, waist_yalm 0.4 or cliff_drop_yalm 0.5. The clearing ends at an unseen wall on a gentle slope: no rock, bank or drop stands there, and the same ground goes on up behind it to about 389 yalm. The rim has to be drawn by hand from the edge of the reached floor. Its corners, read off the cover picture, so good to 1 or 2 map units: "+edge+". It is closed: the data has no exit.","applies_to":{"box":[110,105,398,376]}},
{"id":"walkable-teeth","for":["cartographer","reviewer"],"text":"walkable.geojson has notches along the west, east and south edges, such as at 147,232 and 147,262. The two on the west that were probed are not in the ground: it runs on level there, and the cover data says players reach it. The others look the same but were not probed one by one. Do not copy the notches into the rim.","applies_to":{"box":[138,218,372,372]}},
{"id":"outer-ground","for":["cartographer","reviewer"],"text":"The trim shows the ground on all sides, out to a square edge at about 14 and 494. Only the clearing in the middle is reached. The square edge is where the terrain model ends, not a wall or a cliff. The ground outside the rim was kept so that the slope shows in the heights.","applies_to":{"box":[14,14,494,494]}},
{"id":"bamboo","for":["cartographer","decorator","reviewer"],"text":"Removed: the bamboo that stands round the clearing on all sides, its crowns and all of the stems but their lowest 3 yalms. The crowns hung over 27% of the reached floor. What is left as dark green patches is low undergrowth along the rim, no wall and no water. The scraps outside the terrain at the east and north edge are leaves of the bamboo.","applies_to":{"box":[0,0,512,512]}},
{"id":"slab-rock","for":["cartographer","reviewer"],"text":"A grey rock with a sloping top, about 376 to 377 yalm. Its south and east faces stand about 2 yalm over the ground; on the north and west its top is about level with the ground. The data counts the top as reached floor, so the trim shows it as floor. It is the only rock in the clearing.","applies_to":{"box":[137,138,154,153]}},
{"id":"no-gamemap","for":["reviewer"],"text":"There is no game map for this map, so no shape it draws was removed. The trim was judged by the 3D views and the floor data alone.","applies_to":{"box":[0,0,512,512]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 292/103, Reisenjima Henge, r0

## Trim

One trim, `arena`: a single clearing on one level, 371 to 379 yalm, with no rooms and no exits.

- `cut` above 3 yalm: the crowns and stems of the bamboo. The crowns hid 27% of the reached floor. The undergrowth along the rim stays.
- `keep` the ground meshes: the slope behind the clearing rises more than 3 yalm over it, and the cut alone would have ended it in an edge that is not there.

Tried and not used: removing the bamboo by name. It also took the undergrowth on the west side, which is in the same objects.

Cover: passed, 99.99% of the reached floor is visible. One patch no picture shows, 32 map units² at 530,850 px: ground under the rock in the northwest, which nobody reaches.

## Wall lines

The preview has none, and three other tracing settings brought none. The clearing ends at an unseen wall on open, gently rising ground. No tracing setting is saved. The cartographer has to draw the rim from the edge of the reached floor; `unseen-rim` in the handoff has its corners.

## Remarks and findings

None in this round.

## Unsure of

- The rim: its place comes from the floor data only. Nothing in the 3D view marks it but the undergrowth and bamboo near it.
- The notches in `walkable.geojson`: two were probed and are not in the ground. The rest are taken to be the same.
- The rock in the northwest: the data says players reach its top (8 yalm²). If the reviewer sees it as a rock nobody gets onto, it wants a `notfloor`.
""")
