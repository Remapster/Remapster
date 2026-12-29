# Silver Sea Remnants, map 76/4: cartographer, r1

**This round**
- F002, fixed: 28 doorways are now necks, 6 px long and 8 px wide, with an end wall on the corridor and the two sides drawn between. The two doorways between rooms side by side were necks already. The floor follows.
- F001, fixed: the centre hall has one outline, wall-t03769. wall-tae9c4 is out.
- There are no remarks. The brief changed only by my own handoff entries.

**Drawn.** All halls and corridors of the one storey, as laid floor with straight built walls, in three groups: West Halls, Centre Halls and East Halls. These group names are mine; the game names no areas. The east half is the mirror of the west half about x 1024, as in the data.

**Moved on purpose**
- Each neck is 6 px long everywhere. The traced ends of the corridors lie 5 px from the hall or less, and ragged; I moved them by about 1 px so that all doorways are alike.
- Every doorway has its true width, 8 px. The game map draws most as wide as the corridor.

**Left out on purpose**
- Pillars, small wall bumps, and the niches of closed gates.
- A ledge round the three platforms: they are 0.5 yalm and about 1 yalm high, and people walk onto them.

**What the checks say**
- `lint` finds nothing.
- `reach` lists the whole floor as an island, as the map has no exit. It is marked as meant.
- `doors` finds both doors open.
- `drops` lists only drops of 1.3 to 1.5 yalms. Those I looked at are pillar bases.

**Unsure**
- I could not compare the necks with 76/2, 76/3 and 76/5, as this folder has only this map.
- With the necks, two walls stand 6 px apart at every doorway, true to the data. At normal size they read as a dark band beside the opening.
- The centre platform (1024, 1056) is right at the limit of a ledge. I left it without one, as a sloping way leads up and the game map draws nothing.
- The brief calls the five climbing corridors ramps. The 3D view of the north west one shows treads, and the others look the same from above, so I named them to the decorator as stairs.
