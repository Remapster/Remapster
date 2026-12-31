# Rala Waterways [U], map 259/7, round r0 (regeneration ticket)

**Remark channels-run-on-beside-the-ways: done at all 14 places.** Both lines of the wall now end 7 px before the edge of the walkway, 16 px from its middle, and a short line across joins them there, on both sides. The channels of the two basins join through these 28 strips. The ground texture shows the channel at every one of the places. The handoff tells the decorator that the water goes on through the strips.

**Kept.** The floor of the walkways and halls, and floor-2, floor-3 and floor-4 as they were changed on master. Only ends of basin walls were changed; no line was added or removed.

**Still so from the last run, on purpose**
- Traced lines are straightened and their gaps closed.
- The middle corridor has the width of the walkable data (18 px); the traced line lies 2 px inside it.
- The floor runs through at the doors _p77 and _p78, where the picture has a dark gap.
- Left out: roof beams, racks, crates, barrels, low platforms, the pillars and small blocks in the basins, all pieces of level 1, and the niches of about 4 px in the outer sides of the strips.

**Checks.** `lint`, `reach` and `doors` report nothing. `drops` still lists 22 drops of up to 3.2 yalms beside walked floor. By their places they are the racks, crates, barrels and low platforms in the halls, which get no line.

**Unsure**
- Whether the bars the game map draws at the three gates should be shown.
- The pillars in the basins are not on the game map; an editor may want them.
- The area names in the drawing are descriptions of the cartographer's; the game gives none.
