# Survey of 259/10, Rala Waterways [U], round r0

One trim, `waterways`: the whole map. No floor lies over other floor, so it needs no second one.

## What is removed, and why

- The ceilings: everything more than 3 yalm over the floor. A second cut at 12 yalm takes two scraps of vault left at 26 to 28 yalm; the highest floor is at 7.5.
- The roof timbers of the seven wooden halls and the east corridor. The data counts beams as walkable, nobody gets there.
- Workbenches and their crates (southwest hall), stacked planks (northwest hall), barrel racks (northeast hall): furniture that hid the floor under it. Their tops are marked as not floor. The low platforms under the workbenches stay.

The game map draws none of these.

## Result

- Cover passes: all of the target shows (1.0000), after 0.9857 with the ceilings alone.
- Under "Floor no picture shows" stand the timbers and furniture tops, and three real patches of 25 square map units: the ends of the walkways at the passages to 259/3, 259/4 and 259/5. The floor is in the data, the planks are not in this map's geometry. No trim can show them; `handoff.json` says to draw them.
- Wall lines: 135, defaults kept. `city_shortest_line_yalm` 6 was tried and changed next to nothing.

There was no feedback and no finding.

## Unsure

- The game map fills the deep floor round the decks with green. The data has no water there.
- At the doors _p7f and _p7g the picture has a gap where the floor goes on. I take it for a moving bridge or a door that is not in the fixed geometry; the game map draws the way through.
