# Cartographer, 37/0 (Temenos), round r1

## This round
- F001, fixed: the five supports of each shaft are drawn across the rim, and the four pieces of rim they cut off have paler walls. In r0 I had left the supports out as narrow nooks, which was wrong: they take the whole width of the rim. Nothing outside the shafts changed.
- The brief changed only by my own handoff texts; nothing to redraw.

## Drawn
- Four halls, the east chamber, two corridors and two shafts, all built walls and laid floor.
- Seven inner gateways, open 24 px each. The outer gates are shut.
- Seven ledges: three in the north-west hall, two beside the ramp in the north-east hall, two beside the ramp in the south-west hall. They cover every line in stops.geojson.
- Both shafts from one drawing, 320 px apart (T-07): outer wall, rim, pit, and the way with its round platform on floor-L1.

## Moved or left out on purpose
- Lines across the gateways: they are the edges of the sills.
- Slight bulges in the north and west walls of the north-west hall, and small jogs at gates and in the east chamber (W-07).
- Traced lines inside the rings (feet of the supports, below the platform), and the one across the east way at y 1334, where the drawn corridor floor ends.
- The east corridor's walls stand 5 px outside the traced ones, at the edge of the walkable floor, as in the west corridor.
- Several traced lines are joined into one wall, so the drawing keeps only some of their ids.

## Unsure of
- The shaft rims: the two upper pieces are reached floor here, by slope and data; the surveyor reads the rims as no walking ground.
- The three supports with beams: the floor data runs on under them, but there is hardly room to pass. Drawn closed, not tried in the game.
- Pit or hole: I found no drawn floor below on this map and did not look at the zone's other maps.
- The outer gates: shut by the data, not checked in the game.
- The way and disc of each platform have no picture; they come from the floor data.

## Checks
- `lint` and `drops`: nothing found.
- `reach`: the main floor is an island, as there is no zone line, and so are the eight cut-off pieces of rim; all marked as meant.
- `doors`: _110 narrow and _11q without a wall; both explained in the handoff.

## Outside the sandbox
- In r0, one command listed the names in the zone's run folder (`ls ../..`), outside the sandbox. No file there was read or written.
