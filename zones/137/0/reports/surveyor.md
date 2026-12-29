# Surveyor's report, Xarcabard [S] (137/0), round r0

## Trim

One trim, `field`. All walkable floor is on level 0 and none lies over other floor, so one is enough.

- `cut` above 6 yalm: takes off the cliff overhangs, the tunnel roofs at the ends of the ways and the castle gate over the way west. Without it the cover was 96.9 %, now it is 99.8 %.
- `keep`, terrain tiles by id: no walkable floor is on them. They hold the round hill at H-6 and the outer cliffs the game map draws. The cover is the same with and without them.

I also tried cutting only in boxes over the tunnels and the gate. It passes too (99.0 %), but the outlines of the plateaus and of the south cliff come out broken: 305 wall lines, against 191 now. The tracing settings are the defaults.

## What the trim removes

The plateau tops, with the oval crater the game map draws at I-7, and the outer cliffs on tiles that also carry walkable floor. The cover lists 20 places without a picture; all are high ground nobody reaches. The ones the game map draws are in `handoff.json`.

## Remarks and findings

None this round.

## Unsure

- The west part, with its crevices, and the tunnels are walkable in the data, and the game map does not show them. I kept them.
- The kept tiles look like square patches. If their sides mislead, the `keep` can go without loss of floor.
- The crater at I-7 has to come from the game map.
