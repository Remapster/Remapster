# Surveyor's report, 63/5 Lebros Cavern, r0

One trim, `caves`, shows the whole map: tunnels, chambers, the hall and the lava cleft with its ways across. The cover passes: 98.9% of the floor shows.

## What the trim does

- It cuts everything more than 3 yalms over the floor: the cave ceilings.
- The lava sheets (`mag_camid`) are marked as not floor. They lie under the caves as large squares. Counted as floor, they made the cut remove the bridges and ledges over the cleft.
- Bumps high on the cleft's walls are marked as not floor. The four boxes leave out the high path from the north middle tunnel.

The result shows two bridges and one sloping path over the cleft, which the game map draws as a plain passage.

I tried removing the lava sheets as well. That takes away the false wall lines at their edges, but leaves the pools empty and fails the cover (96.9%), so they stay. The false lines are listed in `handoff.json` for the cartographer.

## Floor no picture shows

The cover lists four places, all of them lava sheets marked as not floor.

## Remarks and findings

None in this round.

## Unsure

- Whether people reach the short ledges on the cleft's walls (about 41 to 50 high). They are kept as floor.
- Whether the lava pools should be drawn. The data has an unseen floor over them, and the game map does not draw them.
- How the cleft should look: the game map shows no depth there.
