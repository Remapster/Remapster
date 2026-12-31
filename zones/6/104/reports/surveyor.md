# Survey of Bearclaw Pinnacle, 6/104, r0

## The trim

There is one trim, `pinnacle`. The map is a single way: an ice tunnel from the south, an arena at its north end and a dark crevasse behind the arena. No walkable floor lies over other floor, so one trim shows it all.

| operation | what | why |
|---|---|---|
| cut, 3 yalm over the floor | roof and upper walls | they hide the whole floor |
| notfloor, G-12 (P16) | flat top of a rock lump on the tunnel wall | over 5 yalm above the floor, icicles under it, no way up seen |
| notfloor, I-11 (P15) | the same | about 8 yalm above the floor |

The cover passes: 99.8 % of the trim's target and of all reached floor is visible. What stays hidden is mostly a strip of the crevasse floor under an overhang. "Floor no picture shows" lists only the two rock lumps.

## Remarks and findings

None in this round.

## Unsure

- **Wall lines.** The preview gives 14 lines, all from the city-wall-tracer, with gaps at the tunnel's bends and hardly any line round the arena and crevasse. The natural tracer gave none. I tried `waist_yalm`, `reach_yalm`, `cliff_run_yalm`, `gap_yalm`, `shortest_line_yalm`, `ray_spacing_yalm` and `smoothing_px`; the result was the same each time, also with the natural tracer switched off. On a map all of rock this may be a fault in mapgen; I did not find the cause. `city_shortest_line_yalm` 2 only added 8 short strokes, so no setting is saved.
- **The crevasse.** Its bottom is about 5 to 7 yalm below the arena. The data calls it reached, so it stays floor. I could not prove that players can get down there, and saw no way back up.
- **The rock lumps.** The data calls their tops reached as well. The floor probed around them is far lower, so I went by that and the 3D pictures.
- **The south end and the exits.** The tunnel stops at the edge of the data with no exit there, while both exits of the data lie in the middle of the tunnel.
