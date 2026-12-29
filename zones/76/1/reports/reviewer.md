# Review r0, map 76/1 (Silver Sea Remnants)

All 23 cells looked at. No findings.

## What the checks flag, and why it is fine

- lint, 16 loose ends: 4 are the jambs of the doorways at (803, 896) and (1245, 896), 12 the free ends of the three screen crosses.
- doors, 10 with "no line": the wall with the gap stands about 3 px beside each door's position. All ten are open.
- drops: the tallest is 1.6 yalm, 1.6 yalm long. They are spots at the feet of columns along the halls' walls, not ledges.
- reach: one island, as the map has no exit. No way is cut off.

## Unsure

- **Height tone.** The floor climbs from -16 to 0 yalm in five levels, yet all of it has the same tone. mapgen's own limits count 16 yalms as little height, and H-01 says such a map hardly changes colour, so this is no finding. The flights show that the floor climbs, but not which way. If the editors want the levels to show, `mg tone` can set the heights.
- **Platform at (1024, 960).** It is drawn as a landmark with the paper colour inside. The data counts its top, about 1 yalm up, as walkable, with a step on the south side that is not drawn. The texture shows a blue plate; the height map shows a flat top, so I agree that it is no water. The game map does not draw it.
- **Screens and plinths.** The game map shows neither. The screens are about 8 yalms high and people walk round them, so I agree with drawing them. The plinths are only 0.5 yalm high; they are a choice of the decorator that explains the hall.
