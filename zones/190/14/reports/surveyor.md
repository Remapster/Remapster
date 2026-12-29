# Survey of 190/14, King Ranperre's Tomb, round r0

There was no feedback and there were no findings.

## The trim

One trim, `tomb`, shows the whole map: a round chamber, its antechamber behind a door, and the corridor south to 190/2. No walkable floor lies over other floor, so one trim is enough.

- **Cut at -5.2 yalm**, 2.3 yalm over the antechamber floor. It takes away the vaults, the leaning upper walls and the upper part of the monument. At -4 the leaning walls hide more floor (98.2% visible), and at -6 the cover fails (97.3%).
- **Not floor: the niche sills.** The data counts the sills of the wall niches as an upper level. They are about 4 yalm up, and no way up was seen.
- **Not floor: the monument's faces.** A stone monument stands in the middle of the chamber. Its foot stays in the picture.
- **Tracing:** `waist_yalm` 0.5 and `shortest_line_yalm` 4. The map is so small that the defaults dropped most of the chamber wall: 182 px of lines, now 286 px.

## Cover

It passes: 99.2% of the target and of all floor is visible. No patch of 20 square map units or more is missing. The two notfloor operations take 28.7 square map units out of the count. Before them, with a cut 4 yalm over the floor, 93.3% was visible.

## Unsure

- **The niche sills.** I judged them from the pictures and their height; I have not tested whether a player can get onto them. If an editor wants them as floor, they need a trim of their own.
- **The chamber's outline.** Floor runs into low openings between the wall piers, which gives a scalloped rim. The game map draws a plain circle. The cartographer has to choose; see `chamber-wall` in the handoff.
- **The wall lines still have gaps**, on the chamber's east and south-west sides and on the antechamber's west side. See `wall-line-gaps`.
