# Cartographer, map 37/124 (Temenos), round r0 of the regeneration ticket

I went on from the finished drawing and changed only what ticket-2026-12-31 and the findings F001 and F002 ask for. There is no game map; shapes and positions come from the floor data, the height and texture maps and the 3D view.

## What I did with each remark
- **ticket-2026-12-31, F001**: the four chambers at F-7, F-9, J-7 and J-9 are now cross-shaped. Floor and wall step out to the back of each bay and stay closed there.
- **ticket-2026-12-31, F002**: at the six sealed side gates on each half, the wall steps back 11 px to the gate, 33 px wide. That includes the gate at D-6 (549-577, 798-807), which the finding said may stay out: it is as deep as the one opposite.

## Moved or left out on purpose
- The bay towards the balcony hall ends on the hall's wall, one line for both. The real sill stands 5 to 12 px further in.
- The bays have plain square corners; the small shoulders beside them, about 5 px, are left out.
- As before: small jogs beside the open gates, the crystals, and the bottoms of the warp shafts.

## Checks
- The preview composes, and I compared it with the texture map on both halves. 3D views of two chambers and four gates show windows over a sill and shut gates; the rest I judged by the floor data, which is the same there.
- `svgq finish` still lists 12 free ledge ends at the ramps, door _11o as narrow, drops inside the warp shafts, and the whole map as one island, as the map has no exit to walk out of. None of these is at a line I changed, but for the island, which every outer wall bounds.

## Unsure of
- The back 7 to 9 px of each chamber bay is a sill 1 yalm high, which people cannot walk up. Without it a bay is about 8 px (1.25 yalms) deep, which W-07 would let go. I followed the remark.
- From the last run, still open: whether anyone can walk at the bottom of a warp shaft (then it is a hole and not a pit); door _11o, drawn as wide as its arch (18 px) and not as its box in the data (37 px); and whether the low step round the central square should have a line.
