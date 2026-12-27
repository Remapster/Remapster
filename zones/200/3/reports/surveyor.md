# Survey of 200/3, Garlaige Citadel, round r0

One trim, `tunnels`, shows the whole map: no walkable floor lies over other floor.

- A cut 3 yalm over the floor takes the ceilings away.
- Two cuts at a fixed height, in boxes, take the lintels over five doorways: their tops counted as floor, so the first cut left them standing.
- `notfloor` on the furnace in the north-east room: its top is no floor. It stays in the picture.

The cover passes: 99.05% of the trim's target, 99.0% of all floor, and no patch of floor is missing. What is hidden is a thin rim along the walls.

The wall tracing keeps its defaults. I tried `city_shortest_line_yalm` 2, `gap_yalm` 8 and `reach_yalm` 3 for the gaps along the stairs; the first only added short pieces, the others changed next to nothing.

There were no findings and no feedback.

## Unsure

- **The passage to 200/14 at (320, 264)** (`passage-200-14-wall`): a wall fills the archway in the zone's geometry, and the game map closes the corridor. The walkable data goes through it. I suggest an opening.
- **The hole in the ceiling at (301.5, 264)** (`ceiling-hole`): I cannot tell whether people fall in there.
- **The gaps in the wall lines at the stairs** (`wall-gaps-at-stairs`): the cartographer closes them.
