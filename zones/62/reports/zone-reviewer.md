# Zone review r1, zone 62 (Halvung)

Looked at: 62/1 and 62/3 whole and at the changed spots, against 62/2. All five findings are fixed. Two new ones, both low: the cauldron on 62/2 (decorator), and a question about the small lava pools (data).

## What I am unsure of

- **Can people walk over the small lava pools?** In r0 I called every pool a pit under W-12 without testing whether people can walk there. The cartographer of 62/3 doubted it, and the data supports the doubt: in the pools I measured there is an unseen floor over the lava, about 1 to 2 yalm below the floor beside it, and `walkable.geojson` counts it as floor. Whether people can step in and out needs a look in the game. If they can, the small pools on 62/1, 62/2 and 62/3 should be floor, not brown, and the fixes I asked for on them go back. The long chasms and the lakes are not in doubt: there is only lava at the spots I measured, 13 yalm or more below the ways.
- **The colour of lava, for the editors.** The game map fills some lava with gold; M-04 keeps lava ochre and W-12 fills a pit brown. The three maps now agree on brown, but no page says outright how lava is drawn.
- **How people get to 62/3.** It has no exit, and `passages.json` has no passage to it. It may be a warp; I raised nothing.
- **Sides of the passages.** Dashed on 62/1 at three places, solid on 62/2. compose decides that, so I raised nothing.
