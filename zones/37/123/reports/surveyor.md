# Survey of 37/123 (Temenos), r0

There was no feedback, no finding and no game map. The cover passes.

| trim | shows | cover |
|---|---|---|
| `halls` | every hall and corridor, both balconies, the ring level of the two round chambers | 99.5% |
| `below` | the floor under the two balcony rims, and the shafts of the round chambers | 98.6% |
| all floor | | 98.6% |

## Why

- **Two trims:** the balconies (height 6) overhang the halls beside them (0.1), and the ring level of the round chambers lies over the shafts.
- **Cut at 2.3 yalm:** the walls lean in over the edge of the floor from about 2.6 yalm up. A cut at 3 left 96.5%.
- **`notfloor` above 7.2 yalm:** window sills, beams, pillar heads and the tops of door frames. The highest walked floor is at 6.6; the steps at 7.0 in the niches of the four small rooms stay in the count. This takes 879.5 square map units out of the count. Without it, all floor was at 97.25% and did not pass. I looked at pictures of the middle hall and one corner hall and probed a grid of points over the whole map: what lies above 7.2 is narrow or in small pieces. I did not look at each ledge.

## Floor no picture shows

The cover still lists 10 places, all in the two round chambers: the bottoms of the shafts (-4 west, -20 east) and the platform at 1 to 2.7. The data has floor there, but nothing is drawn. They stay in the count.

## Unsure

- Whether the platform at 1 to 2.7 is a lift, as it looks, and whether people ever stand on the shaft bottoms.
- Whether people get into the west chamber: the simulated walker says no.
- The outer walls of both chambers have no line in the preview. I tried `reach_yalm` 4, `waist_yalm` 0.5 and `city_deepest_line_yalm` 20 on `halls`; none helped, so tracing stays at its defaults.
