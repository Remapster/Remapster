# Surveyor's report, 10/102 The Shrouded Maw, r0

There is no game map, no remark and no finding for this map.

## The trim

One trim, `hall`, shows the whole map: a square chamber with a stone platform, the hall north of it, the stairs from 0 up to 8 yalms, a big door and the upper end. No walkable floor lies over other floor except the platform's top, and nothing walkable is under that, so one trim is enough.

1. `cut` 3 yalms over the floor: the ceiling and vault.
2. `cut` at height 11 round the big door: its lintel and arch hid the doorway floor.
3. `notfloor` inside the platform: the data has floor at 0 yalms within the solid block. Its box is kept inside the block, so the ground beside the stairs still counts.

The cover passes with 99.8%; without the third operation it would be about 94%.

## Wall lines

The defaults are kept. The side walls along the hall's stairs have no line. Other values for `waist_yalm`, `reach_yalm` and `city_deepest_line_yalm`, and cuts at 2 and 3.8 yalms, changed nothing; `city_shortest_line_yalm` 2 only added short pieces. The handoff gives the position of those walls.

## Unsure of

- How far to draw north. The exit to Pso'Xja lies on the stairs, but the hall goes on past it to a cut-off end without a wall.
- Whether the big door ever opens.
- The `notfloor`: the style guide does not name the inside of a solid block. The 3D pictures show it closed on all sides.
- The brief calls the map a battlefield; its shape is that of an entrance hall, and the zone has other, larger geometry elsewhere.
