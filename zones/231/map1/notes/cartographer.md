# Northern San d'Oria (231), map 1, round 1 (drawing)

No notes and no findings this round.

## What I drew
- **Floor L0**: the footprint of the L0 height map, split by area and simplified. It covers the floor under the water (moat, guild channels, the pool), per "Floor nobody walks". The wall-top strip north of Ranperre Gate is taken out. The lawns are extra `rm-f-floor_field` pieces, read from the texture's green.
- **Walls**: the L0 traced lines, cut down area by area. A measured drop check backed each cut:
  - cut as strays: lawn-edge lines (no drop; 3D view shows kerbs, not fences), the fountain rim and planters, pillars and posts in the water, log piles in the carpenters' pond, and lines across walkways (the plaza, the drawbridge road, the guild cross-passage).
  - cut inside rooms, so the outlines stay empty: inn, consulates, Windurst consulate.
  - ruled by hand where the tracer had only stubs:
    - Ranperre Gate's outer walls and its stair to Watchtower Road;
    - both walls of Watchtower Road;
    - the cathedral cross;
    - the residential way's zigzag;
    - the moat's chamfered banks.
- **Rooms**: all 13, re-ruled by hand from the measured outline, each open at its door. `svgq doors` gives all open except _6fd, the inn's inner back door, which is off the outline. floor-114 is the separate landing behind _6f6.
- **Upper level**: P7, P2, P4 and P6 in `floor-L1`, with the walls under them moved to `walls-hidden` by `split-hidden`.
- **Context**: the exit roads, in group `exit-roads` (a group named `context` is refused by compose).

## Checks
- `svgq reach`: all 6 exits reach. The remaining islands are:
  - water;
  - the cathedral nave behind its doors;
  - room interiors;
  - the furniture landing;
  - the wall tops.
- Fixed along the way:
  - Watchtower gate: my jambs had narrowed its mouth.
  - Residential way: a traced water edge crossed its mouth.
  - Consulates: porch lines blocked their doors.
  - Weapon shop: its porch was walled off.
- `measure drops --min 6`: what is left is inside the cathedral's south-east garden and interior.

## Unsure
- **Cathedral**: the outline is fitted to the measured floor and squared to 45°. The porch width and the hall/nave split are my reading.
- **Room 358/357 doors**: the doors sit about 8 px outside the rectangles, so each gap is on the edge nearest its door.
- **Laborman's Way**: the most complex area, still the least simplified.
- **The pool south-east of the guilds**: it and its roofed structures (L1 shows ledges at -3/-4 there) may need the reviewer's eye.
- **Drawbridge north end**: left open toward the Chateau. Reach does not depend on it.
- **Upper pieces left out**: P22, the Ranperre alcoves and the cathedral galleries are not drawn in `floor-L1`.

## Round 2

- **Water (F001)**: scratch/water.py finds the water from the L0 heights (moat and pool below -7.5, channels below -19). mkfloor.py cuts it out of the floor. Floor pieces under 45 px² are now dropped.
- **Moat (F005, F007)**: an octagon on the railings. The east side stays at x 1788, where the railing is in the texture and steps maps. The finding said 1730, but that is still water, so F005 is answered "partly". The west and north sides run to the bridge, and the floating wall-11 is cut.
- **South gate lawns (F011)**: walls at x 1131 and x 1301, down to y 1303. The floor and lawns are clipped to them.
- **Doors (F012)**: the room edges of 357, 358 and 353 now pass through their doors, and all 13 room doors read open (_6fd is the inn's inner door, off the outline).
- **Guilds (F002)**: rooms 349/350, 355, 351/352 each keep one outline, with their traced copies, balcony lines and stair jogs cut. The street walls are fewer, longer runs. E-2 is empty but for the street's tip. Reach went from 40 islands to 37, with no new ones.
- **Unsure**: wall-t2a702 is kept as a step-lane edge beside wall-t38711. The strip east of the moat's east side is still floor. Lint's gap from wall-tb54ea to wall-9 does not match their points.
