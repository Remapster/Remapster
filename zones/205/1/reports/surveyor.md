# Survey of 205/1, Ifrit's Cauldron, round r0

One trim, `tunnels`: the map has one storey of cave tunnels, falling from about 0 in the north and west to about -16 yalm in the east.

- **Cut:** everything more than 3 yalm over the tunnel floor, and two fixed cuts for rock slabs far from any tunnel.
- **Not floor, rock tops (12 boxes):** the top of the solid rock was counted as floor. It lies about 12 yalm over the tunnels. One height limit for each block of the zone separates the two.
- **Not floor, base plates (12 boxes):** thin plates outside the tunnels' rock walls, with no way to them.
- **Not floor, plate edges (25 boxes):** flat collision plates that run on behind the rock walls.

**Cover:** 98.7 % of the target and of all floor, passed. This rests on the not-floor boxes: before them it was 97.4 %, with the rock tops counted as floor. With the rock tops and base plates out it was 95.0 %; the plate edges brought it over 98 %.

**Floor no picture shows:** what is left are collision plates with nothing drawn over them, at pits and wall edges, and what is marked as not floor.

**Feedback and findings:** none this round.

## Unsure

- The boxes at the plate edges are straight, the rock is not: a few may take a sliver of real floor at the wall.
- The tunnel piece in G-10 is sealed and not on the game map. It is kept as floor nobody reaches (handoff `g10-tunnel`). An editor may want it left out.
- The tunnel behind the exit to Yhoator Jungle: how far to draw it (handoff `behind-exit`).
- Slabs outside the tunnels still give wall lines in the preview (handoff `outer-slabs`).
