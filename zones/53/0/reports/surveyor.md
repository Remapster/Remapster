# Nashmau, 53/0: surveyor, round r0

No feedback, no findings. Two trims; the cover passes (street 99.2%, upper 100%, all floor 99.2%).

## Trims

- `street`: both halves of the town, their stairs, the two ways between them, the three ways out and the pier. Everything more than 3 yalms over the floor is cut: roofs, towers, gate arches.
- `upper`: the walkway at 6 yalms with its eight crossings over the streets (six over gate arches, two small bridges). The street trim cuts these away to show the way below, so they need a trim of their own.

In both trims:

- The ferry at its quay (room 571, its gangway and cargo) is marked as scenery and removed. It is a ship's hold with beams, crates, barrels and lanterns. The style guide (F-05) counts no ship at a quay as floor, and the game map draws only water there.
- The two harbour towers are kept, as the game map draws them and no floor lies under them.
- Three curved parapet tops over gate arches are marked as no floor.

"Floor no picture shows" lists two places, both parts of the ferry.

The hidden 0.8% of the street is narrow strips under arch stumps, a stall roof and a shop front. No way is broken by them.

## Unsure

- **The ferry.** The brief lists room 571 as a room to draw and the data says players reach it. If the editors want it drawn, take the `scenery` and `drop` operations out of both trims and add `{"source": "sub"}` to the target of `street`. The gangway has no mesh, so no trim can show it.
- **The harbour towers** show in the pictures but get no wall lines; they must be drawn from the picture.
