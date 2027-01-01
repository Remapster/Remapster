# Review r0 of 72/6, regeneration ticket #1862

One new finding, low, for compose: the pale wall has a darker stub of about 2 px at both ends, at (962, 971) and (962, 1077), where two half-opaque pieces overlap. None were open. The one new remark is followed:

- **ticket-2026-12-31**: the outer wall of the low terrace, wall-tde800, is pale on its whole length: the north side, the curve and the south side. It has `data-unreached="1"`, and no other wall has it. The ledge, the walls of the entrance hall and the two columns have full lines, the floor has its usual tone with the shadow below the ledge, and no red arrow is on the map.

The older remarks still hold: no arrow at the ledge (no-drop-west-hall), and both platforms are the stencil at the asked places (platform-stencil). `gone.md` lists nothing.

## Routes

- Exit to Bhaflau Thickets to the entrance hall, by I-9, I-8, H-8: open all the way, through four narrow doorways and over the stairs. Nothing raised.
- Entrance hall to both teleporter platforms, H-8 and G-8: open floor; the balcony of the round one is open to the hall.
- Entrance hall to the low terrace, H-8 to G-8: closed by the ledge, and the pale outer wall now says that nobody gets there. `stops.geojson` has an unseen wall along the whole ledge that stops people both ways. Raised only the stubs at the ends of the pale wall.

## What I am unsure of

- **The two columns on the terrace**, wall-t7aadd and wall-tc2c24, have full lines, though F-03 makes every wall of a part nobody can reach pale. The remark names the outer walls only, so I raised nothing. This folder shows no other map of the zone, so I could not compare how the others draw them.
- **The blue-grey discs** of the platforms could be taken for water at a glance, but the colour belongs to the stencil the remark asks for.

## Flags of the tools, looked at

- reach: exit z20c and the cut-off terrace are both meant. The exit's doorway is 10 px wide in the data; the terrace is settled by the remark.
- doors: _208 is an open doorway between two short walls. _20r and _20s, at x 1642, lie far from any drawn floor.
- drops: five edges of 1 yalm are the rim of the north platform, which the stencil shows. The sixth is the south wall of the entrance hall, drawn 3 yalms off.
