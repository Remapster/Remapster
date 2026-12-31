# Survey of Mount Kamihr, 282/101, r0

A battlefield: a dark lake with a small green island, rocks in the water and snowy cliffs round it. There is no game map, and there were no remarks or findings.

## Trims

- `arena`: nothing removed. It shows the lake, island, rocks and rim. Its target is the floor inside the cliffs, without the large rocks.
- `lakebed`: cliffs, large rocks and four pairs of small rocks removed. The floor data is a flat square that runs on under them, about a third of all floor. It has this trim so that no floor is written off as `notfloor`. It is not a rim to draw.

The cover passes; its numbers are in the cover run. Without `lakebed` 67.5 % of the floor shows.

## Problem outside the trims

The cliff on the north side (0:20, 0:21) belongs to map 282/0 in the cut, so the arena is open there in all pictures of this map. The trim cannot add it. The cut should give both objects to 282/101, and the survey should then run again. Until then `handoff.json` has the foot of the cliff, read by eye.

## Unsure

- Whether the floor under the cliffs and the large rocks should count at all. The data says players reach it and has no walls there; I did not see this tested in the game. If an editor rules it out, `lakebed` can go and that floor become `notfloor`.
- Whether the lake is drawn as water or as floor.
- The wall lines have gaps along the southern rim. waist_yalm, reach_yalm and ignore_objects_sq_yalm changed nothing, so the defaults stand.
