# Castle Oztroja, map 151/15: survey report, r0 of the regeneration

## Trims
- `halls`: every corridor and room and the pool hall, cut 3 yalm over the floor. The trapdoor room is dropped here, so the low east corridor under it shows to its end.
- `trapdoor-room`: the one place where people's floor lies over other floor, a small sealed room at -24 over the corridor at -40. Everything else is dropped.

## What changed
- What the two trims remove is unchanged. The wall preview gives the same counts as before: 144 lines in `halls`, 1 in `trapdoor-room`.
- New `notfloor` in `halls`, by the style guide's list of what is no floor: the tops of two stone bowls high in the corners of the big hall, and the wall ledges of the four small square rooms. Seen in 3D, the bowls hang about 10 yalm up. The brief had listed them as pieces that cross the floor, which would have asked for bars across the hall.
- `handoff.json`: new notes `hall-bowls`, `hall-edge` and `one-way-drop`; the others brought up to date with the style guide.

## Cover
Passes. `halls` 99.5%, `trapdoor-room` 98.05%, all floor 99.1% (98.4% before the ornaments were marked). No patch of 20 square map units or more is missing.

## Remarks and findings
No feedback and no open finding for this role. F001 is the decorator's, from the earlier run.

## Unsure
- The game map does not draw the trapdoor room. It is real floor, so it has a trim; whether the finished map should show it is for the reviewer.
- The pool: the data names it a pool, its surface is flat and nearly black. The game map draws plain floor.
- The game map fades out the south-west corridor near u 224; the data goes on to u 192. The trim shows all of it.
- The ledges were looked at in 3D in one of the four rooms; the others use the same mesh, at the same height over their floor.
- The wall preview has gaps along straight corridors. The floor is whole there; tracing is at its defaults.
