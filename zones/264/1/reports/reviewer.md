# Review r0, map 264/1

The map is good to use. All 11 cells were looked at; there is one new finding, low, for compose: the free ends of ledge-1 and ledge-2 are blunt.

## Unsure of

- **Hills as no floor.** I agree with the surveyor's hills-not-floor, but it is not proven. In 3D the rims are rock steps, and the necks at the doors stand between high rock. But in the west corner of the north arena, and in the southwest arena, grass slopes run up between the rocks, and the data counts the hills as reachable. Somebody who can try it in the game should walk up there. If it is open, most of the map's outline changes.
- **Passages.** For the same reason only two of the brief's 25 passages are open, the two at height -0.3.
- **Place of the game map.** It shows only a faint wood, so its fit to the data cannot be measured. The wood's outline is right by eye.

## Looked at and left

- `svgq.py doors` reports a wall through _peb and _pec: the game's boxes are wider than the rock necks, and the necks are open.
- `svgq.py lint` reports two loose ends: the two ledges, which are meant.
- `svgq.py drops` lists 97 spots with no line. I looked at the longest, the giant tree's root (2.5 yalms high, about 12 px long): a small, thin thing that can be left out (W-08). I did not go through the others one by one; by their size (the tallest 1 to 4 yalms long) they are rock feet, plants and roots, not ledges.
- There are no labels: neither the game map nor the data has a name to place.
