import json
C="cartographer";R="reviewer"
h=[
("stairs-walls",[C,R],[216,303,264,328],"The wall lines traced on the southern stairs are poor: one side of the east leg has none, and there are short strays across the way. The data's floor runs on under the walls there, about 1 to 2 map units too far, and the pictures show the outer side of the walls beyond the true ones. The true walls are the pale crease inside. Read by eye from the picture, in px: west leg, x about 881 and 911 at y 1232; middle, y about 1264 and 1294 at x 960; east leg, x about 1008 and 1040 at y 1232. The outer corners are cut off at a slant."),
("stairs",[C,"decorator",R],[218,304,262,325],"This whole U is one long flight of steps, from -16 yalm at the top of the east leg (1024, 1216 px) up to 0 at the passage to 177/1 (896, 1216 px)."),
("passage-cut",[C],[219,303,230,306],"The straight edge at y 1216 px is where the data was cut at the passage to 177/1. It is open, about 26 px wide between the walls; a traced line across part of it is wrong. The east leg (1024, 1216 px) is open too: there two pieces of this map meet, and the step in width is only floor under the walls."),
("dead-end",[C,R],[219,276,229,284],"The corridor ends here in a wall, on the game map too. It does not join the stairs south of it."),
("wall-ribs",[C,R],[219,177,293,304],"The corridor walls are a row of shallow bays between ribs, and the round halls have half columns along the wall. The traced lines follow each one; the game map draws them as plain smooth lines and circles."),
("hall-columns",[C,"decorator",R],[238,182,296,274],"Free columns from floor to ceiling, cut off at 2 yalm, so only a faint ring or nothing shows: one in the middle of the north-west hall (960, 832 px) and of the south-east hall (1088, 1088 px), three in the north-east hall (1152, 742; 1128, 780; 1176, 780 px). The game map draws none of them."),
("hall-grating",[C,"decorator"],[279,183,297,201],"The dark disc in the north-east hall is a floor of hexagonal slabs about 0.4 yalm lower than the ring round it. It is walked on like the rest, no hole and no water."),
("hall-door-frame",[C,R],[281,207,295,210],"The thin double arcs beside the way are the ends of the door frame, which stand inside the rock: no walls. Door _mx2 is here; the opening is as wide as the door."),
("small-rooms",[C,R],[209,211,303,269],"The four small cross-shaped rooms each lie behind their own door (_4xy, _4xz, _mx0, _mx1). The data has them as part of the main floor, not as rooms, so the room list is empty."),
("vaults-no-floor",[C,R],[209,177,303,326],"All floor the brief lists on level 1 is the outer face of vaults and walls, over the halls and corridors, where nobody gets. There is one storey only: no bridge and no upper floor to draw. The trim marks most of it as no floor; the small scraps left along the stairs are the same."),
("removed-shapes",[R],[209,177,303,326],"The trim removes no shape the game map draws: only ceilings, the upper part of the walls, the columns above 2 yalm and what hangs from the ceilings."),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,b,t in h],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, 177/9 Ve'Lugannon Palace, r0

## The trim

One trim, `palace`. The map has one storey: three round halls, the corridors, four small rooms behind doors, and a long flight of steps in the south.

- **Cut at 2 yalm over the floor.** The walls lean in over the floor's edges from about 2.4 yalm up. At 3 yalm they hid 5% of the floor.
- **Three `notfloor` boxes.** The data counts the outer faces of the vaults as floor. They lie well above the real floor, and nobody gets there. Each box begins above the highest real floor in it.

Cover: passed. 99.4% of the trim's target shows, and 98.9% of the whole floor. "Floor no picture shows" lists nothing of 20 square map units or more. Before the `notfloor` boxes, the same cut gave 97.3% and 94.2%.

The picture has the same shape as the game map, and the trim removes nothing the game map draws.

## Tried and left out

- Cuts at 1.5, 2.25, 2.5 and 3 yalm, and a separate cut of 3 yalm for the stairs. None gave better wall lines on the stairs.
- Removing the frame of the north-east hall's door. It stays, because its jambs show the width of the doorway. Its ends show as thin arcs in the rock (`hall-door-frame`).

## Remarks and findings

None were open.

## Unsure

- **Walls of the southern stairs.** The traced lines are incomplete there. The positions in `stairs-walls` are read by eye from the picture, to about 4 px.
- **Scraps along the stairs.** Small outer faces of the walls still count as floor there. They are too close in height to the steps to box safely.
- **Columns in the halls.** Whether to draw them is open: they are real, but the game map leaves them out (`hall-columns`).
""")
