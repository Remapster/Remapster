# Review r0, map 112/0 (Xarcabard)

One medium finding for compose, two low ones for the cartographer. All 39 cells were looked at.

## What I am unsure of

- **Barricades on the snow.** Nine or so, about 15 by 35 px each with the stones round them, are left out, as on the game map. The last generated map drew them. W-08 draws free-standing things when they are big, M-03 leaves the choice to the game map; I followed the game map and raised nothing. The editors may see it otherwise.
- **The spur at (681, 883), E-7.** The walkable data goes in under this rock, while the height map, the 3D view and the game map show solid rock. I went by the rock.
- **The Uleguerand exit, F-7.** The way beyond has no thin sides in map.svg. I did not find out why compose left them out for this exit alone; the ledge drawn over the way may have to do with it.
- **Castle Zvahl's towers** are left out, as on the game map. The last generated map had them.

## Checks

- reach: all three exits can be reached. Three islands are parts of covered ways that a cliff on the land above crosses; the fourth, at (1152, 855), is a sliver where two lines meet.
- lint: the free ends are outer cliffs, ledges that run out into a slope, and the step at (1002, 911).
- drops: I looked at the tallest in the list, not at all 460. They are the sides of the road past z340, the barricades and loose stones, the ledge over the Uleguerand way, and the spur at (681, 883).
- labels, leaders, decor-check, doors: nothing to raise. "Beaucedine Glacier" is spelled as on the game map; exits.json has "Beaucidine".
