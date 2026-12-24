# Qufim Island, 126/0: surveyor, round r0

There was no feedback and there are no open findings for me. The findings in the file are from an earlier run.

## Trims

The zone has one floor on one level. Two trims show it.

- **field**: a cut at 3 yalm over the floor. It takes the rock off the caves, the great wall off the ways at its foot, and the roof off the way to Delkfutt's Tower. The tower is kept, as the game map draws it. The plateaus go as well: they hide little floor, but their rims overhang it.
- **land**: nothing removed. It shows what the game map draws and field takes away: the plateaus with their ledges, the great wall and the conduits. Its target is the open fields only.

I tried one trim with cuts only over the caves and the wall. It passed the cover, but the traced wall lines fell from 5521 to 4875 px and broke up along the plateaus (84 lines became 104). So I kept the full cut and added land.

In land, `shortest_line_yalm` is 40 and `city_shortest_line_yalm` is 8, so that it adds few lines beside those of field: it gives 15, and 14 lines are shared between the trims.

## Cover

It passes: field shows 99.84 % of the whole floor, land 99.52 % of its target. The list "Floor no picture shows" is empty. The largest part still hidden is about 6 square map units under the edge of the tower.

## Unsure

- Whether the later roles gain from land as a trim of its own. If it gets in the way, it can go without loss of floor.
- What the two cave arms at (188, 148) and (172, 188) are for. The brief has no exit there.
- The conduits give a few wall lines inside the south cave. I left them for the cartographer.
