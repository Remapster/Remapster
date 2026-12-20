# Port Jeuno (246, map 1): survey, round 1

## Layers
- **L0**, the lower floor: the four docks, the eight agency rooms and their halls, the Duty-Free Shop, the Chocobo Stables and the passage between them. It lies 4 to 12 yalms under the street.
- **L1**, the street (height 0) and the ways west, to Lower Jeuno, Qufim Island and the Residential Area. The street covers the shops and the passage, so one picture cannot show both.

Cover: L0 99.1%, L1 100%, whole floor 99.5%. It passes.

## Notes
- `airship-decks`: done. The cabins (474 to 477) and the decks and gangways are `scenery`, and the cabin meshes are dropped. The pits are open.

## Marked as no floor
- The top of the dock walls (-4) and of the passages behind them. This is the largest, about 3560 square map units. The 3D view shows a sheer wall of 7 to 8 yalms and no stairs.
- The dock awnings and crates, and the roofs of the agency rooms.

## Unsure
- The dock wall tops: the tool counts them as reached floor, and earlier findings (F002, F009, F012) call them quays. I judged by the 3D view only. If someone can walk there, remove the two dock `notfloor` operations on L0 and give the tops a place on L1.
- The narrow strip at the foot of the dock walls (-12.5) counts as floor and is shown. On the far side of each pit it is perhaps out of reach.
- The Duty-Free Shop shows 92%: a rim under its own walls is hidden.
