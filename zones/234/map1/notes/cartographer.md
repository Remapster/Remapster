# Bastok Mines (234), map 1: cartographer, round 1

No notes and no findings this round.

## What I did
- Floor-L0 is the walkable floor of the L0 height map, made with `measure.py outline` and simplified. I added the floor nobody walks: the auction house centre, the depot water channel, and the raised strips by the depot and south of Ore Street. Room floors are cut out of it. The floor past the three road exits is in `context`. Past the Mog House exit there is nothing.
- Walls come from the traced L0 lines. Where the traced lines left gaps along the town's outer edge, I closed them by hand, looking at each gap. The Zeruhn yard uses natural walls. Everything else uses built walls.
- I cut stray lines: scaffold crate edges, Ore Street walkway railings, mine rails, walls past the zone lines, and partition lines inside rooms.
- Rooms: each is a plain rectangle (the inn has one diagonal corner), open at its doors. Rooms stacked over each other each have their own outline. The street walls in front of the inn and the Ore Street shops are kept and opened at the doors.
- Ore Street: the -7 trench, with two plank bridges as floor-L1 and the walls under them in walls-hidden. P11, P18 and P20 are thin overhangs of the walkway along the trench edge, so I drew no piece for them.
- Scaffold decks P8, P9 and P10 are plain floor-L1 boxes outlined as walls.

## Unsure
- The scaffold decks as outlined boxes: the game map does not draw them. I followed the brief's rule for pieces that cross the street.
- East of the Ore Street T at [1336,864,1390,954], the drops are 1.2 to 1.8 yalms with no line. They look like steps or ramps, so I left them.
- Reach lists many small islands. Most are pockets inside or between room outlines, or decks. The 4 exits are all reachable.
- The auction house's inner counter lines are kept as traced. They may want simplifying to fit the game map's half-ring.

## Round 2
- F002: the ramp is open to the street and the stair crossing at its foot is a floor-L1 bar with the trench walls hidden under it. Partly: the bar's side edges stay solid, as the rules ask for a bridge, so reach still splits the trench at each bridge.
- F003: the cellar lines across the north walkway are removed, so the walkway runs whole.
- F004: the stairwell deck and the walkway over its passage are one floor-L1 piece with the passage edges hidden. The stairwell opens to the walkway.
- F007: the plinth in the Mog Court is one rectangle.
- F001, F005, F006: the gap is closed, the counter line in room 265 is gone, and the channel end is closed. The floor slits are filled and the channel strip is now floor.
- Unsure: whether the reviewer will accept solid bridge edges given what reach reports. I drew nothing for the L1-only slopes under the walkway.
