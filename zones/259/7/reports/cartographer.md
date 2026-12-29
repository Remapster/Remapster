# Rala Waterways [U], map 259/7, round r0

There were no remarks and no findings.

**Drawn.** The walkways and halls are one level of laid floor with straight built walls. The outer walls of the basins stand round them, as on the game map. The ways to 259/2, 259/3 and 259/6 are open and run on 32 px in `context`.

**Moved or simplified on purpose**
- Traced lines are straightened, and their gaps closed. The slanted ends at doorways are gone.
- The middle corridor has the width of the walkable data (18 px); the traced line lies 2 px inside it.
- The basins end at their straight walls. The 7 px strips of basin beside the walkways in the doorways are left out.
- The floor runs through at the doors _p77 and _p78, where the picture has a dark gap.

**Left out on purpose:** roof beams, racks, crates, barrels, low platforms, the pillars and small blocks in the basins, and all pieces of level 1.

**Checks.** `lint`, `reach` and `doors` report nothing. `drops` lists small drops of up to 2 yalms at crates, platforms and barrels in the halls, which get no line. The larger ones it lists are the two drawbridge gaps, the wall niches in the basins, and the ends of the ways at the gates.

**Unsure**
- Whether the bars the game map draws at the three gates should be shown.
- The pillars in the basins are not on the game map; an editor may want them.
- The area names in the drawing are descriptions of mine; the game gives none.
