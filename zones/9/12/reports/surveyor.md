# Pso'Xja, map 9/12: survey

## Trims
One trim, `halls`. The map has a single storey: two lift rooms, two square halls, a long hall with two side rooms, two stairs down and the entrance corridor. No real floor lies over other floor.

- One cut, 3 yalms over the floor, takes off ceilings and domes.
- Cover: 99.5% visible, passed. The wall lines are 38, as many and as long as before.

## This run
The regeneration ticket asks for the style guide of today. Most of that is drawing, for the later roles. In my files:

- `trim.json`, one change: the third operation (`notfloor` over the halls) now reaches up to 16.5 yalms instead of 14.5. Wall tops at 16 yalms had counted as floor, and so the lintel over the west doorway at (241.5, 248) was left standing on the picture. It is gone now.
- `handoff.json`: the sizes of the holes, their rims and the lift rings are measured. New are `sheet-walls` (three doorways with a wall across them) and `passages-in-brief` (three passages of the brief that are plain floor). The name Beaucedine is spelled right.

## Taken out of the floor count
- Cornices, mouldings, pilaster tops and wall tops, 3 to 20 yalms up.
- Invisible collision around the lift walkways. Nothing is drawn there: it is the open shaft. The cover lists it under "Floor no picture shows", with the dome ledges; both are left out on purpose.

## Remarks and findings
None were given to this role.

## Unsure
- Whether players can pass the three walled doorways, and from which side. The floor data runs through; the walls are drawn.
- Whether a player can step off the lift walkway onto the invisible collision. It is treated as shaft.
- The end of the corridor east of the zone line (v 349 to 355): kept, since the data has it as floor, but it lies past the exit.
- The round lift-room walls get no traced line. Settings tried in the last run and `reach_yalm` 4 with `cliff_drop_yalm` 0.5 in this one changed nothing useful. The handoff gives centres and radius.
