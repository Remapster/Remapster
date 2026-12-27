# Castle Zvahl Baileys, map 161/15: surveyor, round r0

## Trims

- **castle**: the whole map. Ceilings are cut 3 yalm over the floor. A second cut takes a scrap of ceiling over the open hole in the middle of the great hall. 98.31 % of its target shows.
- **rotundas**: the four rotunda floors at -4, which run on under three balconies each. Everything above is cut, and the middle piece of the great hall is dropped. 99.98 % shows.

Together they show 99.59 % of the floor. The cover passes, and "Floor no picture shows" lists nothing.

`notfloor` takes out what lies above 8.5 yalm: tops of ceiling ribs and door lintels, the upper rims of the rotundas, and an object above a ceiling. The highest real floor is at about 8.

## Wall lines are poor

The preview of castle has 12 lines, 393 px, and almost none along the ways and halls. The upper walls lean over the floor, and the low cut takes them away. Cut heights from 2.5 to 8.9 yalm were tried:

| cut above | wall lines, px | target shown |
|---|---|---|
| 3 (chosen) | 393 | 98.3 % |
| 4 | 419 | 97.8 % |
| 6 | 1877 | 95.2 % |
| 8.9 | 4146 | 85.4 % |

No height gives both, and no tracing setting that was tried brought the walls back. The cover is the gate, so the low cut stays. The cartographer has to take the walls from the edge of the floor (handoff `walls-from-floor-edge`).

## Remarks and findings

None this round.

## Unsure

- Three upright sheets in the great hall (`hall-stray-lines`): taken as no walls, since the game map does not draw them. They may be walls that open and close.
- The hole in the hall (`hall-hole`): the data has no floor there, and the game map does not draw it. How it is shown is for the later roles.
- castle passes by only 0.3 points. What it lacks is nearly all under the balconies, and rotundas shows that.
