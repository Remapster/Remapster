# Report: 72/5, Alzadaal Undersea Ruins, r0

## Trim

One trim, `ruins`. All floor people walk on lies on one level, between -4.5 and 8 yalms, and none of it over other floor.

- `notfloor` above 10.5 yalms, and above 5 yalms in the eastern part (x from 280): tops of walls, ceilings, window arches and pillars, which the data counts as floor. The highest floor people walk on is at 8 yalms, in the east at 4.
- `cut` 3 yalms over the floor: ceilings and upper walls.

Cover: 99.86 % of the target and of the whole floor, passed. The list "Floor no picture shows" is empty. Without the two `notfloor` operations it was 97.8 %, all of the loss at wall tops, which also lifted the cut at the walls.

The trim was looked at beside the game map, and the wall lines in the preview. Default tracing is kept: walls and drops all have lines. The small strokes at pillars and candle stands are left for the cartographer.

## Remarks and findings

None in this round.

## Unsure

- `east-lifts`: that the two platforms in the east hall are lifts is read from their size and place.
- `hall-drops`: the data shows no way back up from the low ends of the north and south halls.
- `west-stair`: the corridor goes on further than the game map draws it. It is kept, as real floor.
