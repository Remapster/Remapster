# Silver Sea Remnants, map 76/4: cartographer, r0

There were no remarks and no findings.

**Drawn.** All halls and corridors of the one storey, as laid floor with straight built walls, in three groups: West Halls, Centre Halls and East Halls. These group names are mine; the game names no areas. The east half is the mirror of the west half about x 1024, as in the data.

**Moved on purpose**
- Corridors run up to the wall of the hall they join (about 5 px longer than in the data), so that one wall line stands there and not two that run together.
- Every doorway has its true width, 8 px. The game map draws most as wide as the corridor.

**Left out on purpose**
- Pillars, small wall bumps, and the niches of closed gates.
- A ledge round the three platforms: they are 0.5 yalm and about 1 yalm high, and people walk onto them.

**What the checks say**
- `lint` finds nothing.
- `reach` lists the whole floor as an island, as the map has no exit. It is marked as meant.
- `doors` says "no line" at _24t and _24u, as the wall stands 3 px beside each door. Both are open.
- `drops` lists only drops of 1.3 to 1.5 yalms. Those I looked at are pillar bases.

**Unsure**
- The pairs of walls between the two halls at the upper left, and at the upper right, are 6 px apart, true to the data. They read as a narrow dark band. One shared line would be calmer.
- The centre platform (1024, 1056) is right at the limit of a ledge. I left it without one, as a sloping way leads up and the game map draws nothing.
- The brief calls the five climbing corridors ramps. The 3D view of the north west one shows treads, and the others look the same from above, so I named them to the decorator as stairs.
