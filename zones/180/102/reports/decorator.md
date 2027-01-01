# La'Loff Amphitheater (180/102), decorator, r0 of the regeneration ticket

There were no remarks and no open findings for the decorator. The ticket's remark (ticket-2026-12-31) is the cartographer's: the corridor's walls are now straight. This map has no game map, so everything follows the texture map and the height map.

## Changed
- Corridor, F-9: both flights of steps now run from wall to wall on the straightened walls. The west flight has seven lines like the east one; the seventh was left out before because it ran along a pier that is no longer drawn. Its first line moved 2 px west, onto the first real step edge.

## Kept as it was
- Arena: the twelve-sided edge of the stage, its two low rails, and the steps between them.
- Exit label "Ru'Aun Gardens" at the stone door at the west end, on two lines. The door did not change.

## Left out
- Water: the data has none.
- Names inside the map: nothing here names the corridor, the arena or the stage.
- The painted rings and hexagons on the stage floor: they are only its texture.
- Red arrows: `stops.geojson` lists no drop, and people walk up every step.

## Unsure
- The flights have three real step edges each, about 18 px apart. The lines follow the 4 to 6 px of F-08, so they show more lines than there are steps.
- The stage's edge is the thin brown line, so that it does not read as a wall. L-01 gives landmarks the darker `rm-s-building`.
