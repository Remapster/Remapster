# Southern San d'Oria, 230/0: survey, round 1

There were no surveyor notes and no open findings.

## Layers
- **street**: streets, squares, passages and the ground storeys of the rooms. Everything more than 2.5 yalms over that floor is cut.
- **upper**: balconies, bridges and upper storeys, with their roofs cut at 2.5 yalms.

The data counts the edges of the balconies and parts of the upper storeys as level 0, because no floor lies under them. Left so, they hid the house doors on street. The `exclude` of street moves them to upper by box and height. The balcony-height passages of the west ring stay on both layers, as the game's map draws them.

## Other operations
- `notfloor`: the tops of the small roofs over the balcony doors and over the ends of the Tanners' balcony.
- `drop`: the far castle view in the north, and two leftover pieces of upper floor (Tanners' Guild, tavern) on street.

## Result
Cover passes: street 99.75%, upper 98.6%, all floor 99.6%. Every room is at 96% or more. The wall preview was looked at for both layers; the default tracing settings are kept.

## Unsure of
- Trees and stall awnings stay on upper. They hide only street there, which the street layer shows.
- The tavern porch and the Tanners' stair have ragged edges on street.
- The Tanners' roof ends at 13.05 were judged to be roofs from one 3D view, at a distance.
- Rooms 338, 340 and 342 show 96 to 98%: the rest is narrow strips along walls and stairs.
