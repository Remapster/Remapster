# Castle Oztroja, 151/1: survey, round r0 of the regeneration

## Trims
- `halls`: unchanged. The map has one floor, so one trim shows it all. Its one operation is a cut 3 yalm over the floor, which takes the ceilings and upper walls.
- I checked it against the style guide of today and found nothing that asks for another trim. `scenery` and `notfloor` are not used.

## Checks
- Cover passes: 99.2% of the trim's target, 98.5% of all floor. "Floor no picture shows" lists no patch.
- Most of what stays hidden is floor in the data inside the solid rock with the statue (231, 264). It stays in the count.
- The wall lines were previewed with the default tracing. They break at the wall pillars of the corridors, as before.

## Handoff
- Corrected `east-stairs`: it is one flight from u 305 to 318, not two.
- New: `trap-door`, `passage-ends`, `ground-kinds`. `rock-pillars` now says that the rocks are solid. The others are kept from the last run and were not all checked again.

## Remarks and findings
There were none for the surveyor. F001 and F002 are for other roles; `rock-pillars` and `passage-ends` may help with them.

## Unsure
- The brief has a trap door at (296, 261.5). The pictures show closed floor, and I could not see the lid itself or where it leads.
- Whether the corridors count as laid or natural ground: the walls are built, the floor shows no paving.
- The west corridor goes on past the zone line (191, 264) to a bend at (168, 272), which the game map does not draw. The trim shows it.
