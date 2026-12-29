# Review r0 of 275/16, Outer Ra'Kaznar [U1], after the zone review

F001, F002 and F003 are fixed. No new finding.

## Checks

- lint, reach, doors, labels, leaders and decor-check: OK.
- drops lists 6 edges. Four belong to the wall feet in the square hall, whose line is drawn 2.1 yalms away. The other two are the small ornaments at (1036, 1152) and (1068, 1152), about 3 yalms wide, so no line (W-08). My last report said they hang from the ceiling; the decorator is right that they stand on low plinths.

## What I am unsure of

- **Corridor width, for the editors.** F002 asked for the edge of the walkable floor, 18 px, as on the other maps, and that is drawn. But the walls a player sees seem to stand further in. In 3D from (956, 945) and (952, 945) the foot of the west corridor's wall comes out near x 949.5, not 947, and the height map has the wall there with floor behind it. So the corridor to walk in is about 13 px wide, and the chamber's north wall stands about 4 px inside its line. The cartographer's handoff leaning-walls says the feet are on the floor's edge; I do not find that. It is 1.5 to 3 yalms a side. I kept F002 as fixed because one width across the zone matters more to a player (Z-01). To change it would mean changing every map of the zone. I cannot see the other maps from here.
- **One floor tone.** The floor lies at -90, -80 and -70 yalms in one colour. That follows from mapgen's own minimum range, so I raised nothing.
- **The passage north** (door _7mp). A closed door fills the doorway in 3D and the game map draws a wall. The way goes on behind it and the brief lists it, so it is drawn open.
