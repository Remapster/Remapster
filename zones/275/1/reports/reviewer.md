# Review r0 (loop 2) of map 275/1, Outer Ra'Kaznar [U1]

F001 and F002 are fixed. Three new findings, all low: one for the cartographer, one for compose, one for data. All 19 cells looked at. Lint, reach, doors, labels and decor-check are clean; the drops check lists the same 14 places as before, none of which needs a line.

## For the editors: which edge does a corridor's wall follow?

The corridors are now 18 px wide and the chambers 54 px across, on the edge of the walkable floor. In 3D the visible walls stand further in: a corridor is about 13 px wide between them and a chamber about 44 px. The floor data runs on behind the walls. I measured this in two corridors and one chamber, with the camera standing behind the wall.

The first drawing followed the visible walls. F001 asked for the wider one, because the zone's other maps are drawn so. I ruled it fixed, as one zone should look as if one hand drew it. If walls are to stand where players see them, every map of the zone is affected.

The cartographer's reply says its first measurement was wrong. By my measurements it was right for the visible walls.

## Unsure

- **The other maps** are not in this sandbox. That they draw corridors 18 px wide, and the root in this shape, I take from F001 and F002.
- **The frame ends at every mouth**: the data lists only two doors here, but 3D shows a frame at the mouths I looked at. Whether the other maps draw them, I cannot see.
- **The root** (1244, 1089) is drawn about 18 px across. That covers the broken floor round it as well as the root.
- **The ledge in the big hall**: that people can drop down and not climb back is read from the heights, not tried in the game.
