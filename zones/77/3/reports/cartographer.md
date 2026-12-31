# Report, map 77/3 (Nyzul Isle), r0

There was no feedback, no finding and no game map. Shapes come from the traced lines, the texture and height maps and the 3D view.

**Drawn.** 17 square halls and 8 corner corridors on one flat floor, all built, joined by openings 16 px (4 yalm) wide. All 10 doors of the brief are open.

**Moved or simplified.** Every hall is a plain square of 144 px and every corner corridor the same L shape, turned. Traced lines moved by up to 4 px for this. Partitions lie on the middle of the pillar rows and run on through the pillars. The 58 partition panels match the gaps in the floor data one for one.

**Left out.** Single pillars, pilasters, recesses, the low step in the corner corridors, the stubs of floor behind the outer walls, and all pieces at 4 yalm and above, which are no floor.

**Closed.** Eight gaps between halls where the 3D view shows plain wall, and two doorways with shut door leaves and no door in the data.

**Unsure.** Whether the gate at 784,1344 ever opens in the game (gate-f11), and what the shut doorway at 944,1024 is for (gate-h8).

**Checks.** `reach` counts the whole map as an island because it has no exit. `lint` lists the free ends of the partitions. `drops` lists the 0.6 yalm step at the foot of the three middle pillars. All are meant.
