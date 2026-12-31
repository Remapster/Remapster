import json
p='out/handoff.json'; h=json.load(open(p)); by={e['id']:e for e in h}
by['spire-way']['text']="By the remark spire-ground-plain-floor the way to the Spire of Dem and the ground round it are ordinary floor: part of floor-5 on floor-L0, with a natural wall of full strength all round (wall-25), closed at the south end. Nothing fades and nothing is in context any more. That the data has no walkable floor south of y 1056 is known: the floor there is an editor's wish, not a mistake. The floor goes on whole under the Spire, which stands at about (1088,1152), radius about 62 px in the texture. In my preview the old exit arrow still stands on this floor and the name Spire of Dem crosses wall-25 near y 1205: both are the decorator's to settle (L-01 on the dungeon page: the tower from the front, the zone's name, no arrow)."
by['spire-way']['applies_to']={'box':[952,976,1224,1304]}
by['spire-gate']['text']="The gate on the way to the Spire has two short built walls at y 992 (wall-23, wall-24), as at the three doors. The opening is 10 px from line end to line end, about 7 px of it clear, and the remark spire-ground-plain-floor keeps it. Keep it clear of anything drawn."
by['tiny-openings-closed']['text']="By the remark no-tiny-openings there is plain floor at (875,752), (1360,949), (725,1104) and (747,1264). The last run saw a small ragged gap in the 3D views at all four. W-12 now says that a small gap one can look through but nobody can fall into stays plain floor. Whether people can fall in here has not been tried in the game."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report: 18/0 Promyvion - Dem, round r0 (regeneration)

## This round
- spire-ground-plain-floor: done. The way to the Spire and the ground round it are ordinary floor on floor-L0, in the shape they had. I joined floor-6 into floor-5, the floor of the north-east part, so that there is one shape and no seam at y 996; the id floor-6 is gone. The outline is a new natural wall, wall-25, from (1076,996) round the closed south end to (1100,996). The gate at y 992 is unchanged and open. In the preview nothing fades and no line crosses the way.
- large-openings-are-pits: was done in the last run and still holds.
- no-tiny-openings: was done in the last run and still holds.
- Nothing else in the drawing changed.

## Left as it was, on purpose
- svgq.py finish lists the free ends of the broken walls, 11 trap doors in the floor and 136 short drops. The broken walls end in the open and trap doors are plain floor. An earlier run judged the drops to be rocks, posts, mounds and short walls; I did not look at them again.
- I did not go through the lines of stops.geojson again.

## For the decorator
- The preview still has the old exit arrow on the Spire's ground, and the name Spire of Dem crosses the new outline near y 1205 (handoff spire-way).

## Unsure
- The four tiny openings: the last run saw small gaps there in the 3D views. Whether people can fall in has not been tried in the game (handoff tiny-openings-closed).
- That the two large openings look black in the game rests on the remark.
- Broken walls: the game map has none. If they clutter the map, they can go.
""")
