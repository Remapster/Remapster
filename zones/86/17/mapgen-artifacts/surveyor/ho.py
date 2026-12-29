import json
R,C,D="reviewer","cartographer","decorator"
h=[
{"id":"pools-across-the-way","for":[C,D,R],"text":"The data marks the ground as water over the full width of the cave at three spots: (294, 261), (230, 266) and (214, 278) in map units. It is a dark, wet-looking hollow about half a yalm to 1.5 yalms lower than the floor beside it; no water surface was found over it. The data counts it as no walkable floor, so the floor stops at each and the wall lines break off or run across the way there. The game map draws the cave running on without a break. Do not draw a wall across; join the walls on both sides past the pool.","applies_to":{"box":[290,258,297,264]}},
{"id":"pool-south-west","for":[C,D,R],"text":"The second of the pools in pools-across-the-way: the same join is needed here.","applies_to":{"box":[227,263,233,269]}},
{"id":"pool-far-south-west","for":[C,D,R],"text":"The third of the pools in pools-across-the-way: the same join is needed here.","applies_to":{"box":[211,275,217,280]}},
{"id":"missing-wall-lines","for":[C],"text":"The wall lines are missing where the cave has a wall: the south side of the way from (208, 282) to (212, 280), and the west side from (229, 267) to (231, 276). Follow the edge of the floor there.","applies_to":{"box":[208,266,232,283]}},
{"id":"north-west-water-cavern","for":[C,D,R],"text":"The dark cavern at the north-west corner is a basin whose bed is about 10 yalms under the cave floor, with rock pillars in it; the ground slopes into it at (250, 220). Nobody can walk there. The game map leaves the wall open here and shows only a pale green patch, no outline of the cavern.","applies_to":{"box":[240,208,256,223]}},
{"id":"north-east-pond","for":[C,D,R],"text":"A pond with water plants in a niche of the wall, 1 to 4 yalms lower than the cave floor. The game map leaves the wall open here and shows a pale green patch.","applies_to":{"box":[274,215,281,222]}},
{"id":"holes-in-the-walls","for":[C,R],"text":"The narrow dark stubs outside the walls are holes high in the rock, out of reach over the cave floor or a pool. The trim counts them as no floor and the game map does not draw them. The brief and the floor pictures still show them as spikes on the floor's edge: run the wall straight past. So do the rock shelves, the small level 1 pieces at (220, 254), (254, 275.6) and (258, 284.4)."},
{"id":"low-bench","for":[C,R],"text":"Piece P13 of the brief is a low rock bench at the foot of the wall, no bridge: treat it as plain floor.","applies_to":{"box":[218,255,221,260]}},
{"id":"boulder","for":[C,D],"text":"The small level 1 piece here is the top of a boulder on the cave floor; the floor runs on round and under it.","applies_to":{"box":[267,226,269,228.2]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Survey of 86/17, Everbloom Hollow, round r0

## Trim
One trim, `caves`, shows the whole map: no walkable way lies over another. It takes away everything more than 3 yalms over the floor, which is the rock ceiling.

Marked as not floor, because nobody can reach them and the game map does not draw them: twelve holes high in the walls, the rock shelves on the walls (three operations) and the top of one boulder. None of these removes anything from the picture.

The cover passes at 98.9 %, and no patch of 20 square map units or more is left unseen. What is still hidden lies in thin strips along the foot of the walls and at the doors.

## Remarks and findings
None in this round.

## What the trim removes that the game map draws
Nothing.

## Unsure
- At three spots the data marks the ground as water over the full width of the cave, and counts it as no walkable floor. I take them as places people walk through, because the game map draws the cave without a break and the ground only dips there by about half a yalm to 1.5 yalms, with no water surface found over it. The data does not prove it.
- The deep water cavern in the north-west and the pond in the north-east: the game map shows only a pale green patch at each. How much of the cavern to draw is for the cartographer and the reviewer.
- The holes in the walls: out of reach by their height (3 to 8 yalms), judged from the geometry.
- Two short stretches of wall have no line in the preview; they are in the handoff.
''')
