# Survey of 205/17, Ifrit's Cauldron, round r0

## The trim
One trim, `cave`. The map is one tunnel with a hall, and no walkable way lies over another, so one trim shows it all.

- `cut` 3 yalm over the floor: takes the rock ceiling away.
- 12 `notfloor` boxes round the three pits of the hall, 112 square map units in all. The data has flat plates at about -43 across the pits, which run on under solid rock. Nobody can stand there. The boxes stop at the pits' edges; the plate inside the pits still counts as floor.

## Cover
Passed: 98.2 % visible (the gate is 98 %). Without the boxes it was 96.8 %. What is still hidden is mostly the remaining corners of the same plates, and thin strips under leaning tunnel walls.
"Floor no picture shows" lists four patches, all of them these plates. The three pits show in the picture, by their rock bottom below the plate.

## Wall lines
The defaults follow the tunnel, the hall and the pits. `waist_yalm` 0.6 was tried and not saved: it changed little.

## Remarks and findings
None in this round.

## Unsure
- Whether players can really walk into the pits. The data says so; the game map draws them dark.
- The style guide does not name such buried plates under what is no floor. I read them as a fault of the data.
- The margin over the gate is small (0.2 points).
- What the doors _5p2 and _5p3 are in the game: nothing shows in the geometry.
- The game map draws the exit going south, the data goes west (`exit-direction`).
