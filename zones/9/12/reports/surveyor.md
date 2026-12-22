# Pso'Xja, map 9/12: survey

## Layers
One layer, `halls`. The map has a single storey: two lift rooms, two square halls, a long hall with two side rooms, two stairs down and the entrance corridor. No real floor lies over other floor.

- One cut, 3 yalms over the floor, takes off ceilings and domes.
- Cover: 99.4% visible.

## Taken out of the floor count
- Cornices, mouldings and pilaster tops 4 to 20 yalms up. This is everything on levels 1 and 2, and the thin rings of level 0.
- Invisible collision around the lift walkways. Nothing is drawn there in this map or in the whole zone: it is the open shaft.

The first cover run, without these, gave 85.5%.

## Notes and findings
None were given.

## Unsure
- Whether a player can step off the lift walkway onto the invisible collision. It is treated as shaft.
- The end of the corridor east of the zone line (v 349 to 355): kept, since the data has it as floor, but probably past the exit.
- The round lift-room walls get no traced line. `reach_yalm` 8 and `city_deepest_line_yalm` 20 changed nothing; `city_shortest_line_yalm` 2 added 19 short pieces and was not kept. The handoff gives centres and radius.
