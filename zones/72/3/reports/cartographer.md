# Alzadaal Undersea Ruins, map 72/3, round r0

There was no feedback and there were no findings. The surveyor's notes in the brief were followed.

## Drawn
- Three square chambers, the corridors between them, the hall with its north and east corridors, the north stairs and the terrace. All of it is laid stone: built walls, built floor, level 0.
- Nine doorways at about their true width (7 px clear for 6.4 px), where the game map leaves the corridors open.
- The drop from the hall to the terrace (4.5 yalms), with the rounded balcony, as a ledge. The game map has no line there.
- The way behind the north door, which the game map leaves out.

## Moved or left out on purpose
- The two walls between a chamber and a corridor, about 5 px apart, are one wall.
- Pilasters and small stubs along the walls are ruled straight. There is no opening at the false openings the surveyor names.
- The outer arcs, the pillars of the arcade and the rock south of the terrace are scenery. The map ends at the arc of the arcade.
- The other columns, low bases and basins are left to the decorator. The drops `measure.py drops` still lists lie at the poles round the basins, the feet of columns, the door frames and the scenery in the south.
- The trap doors _20r and _20s lie far outside this map's floor, so nothing is drawn there.

## Unsure
- Whether players can open the north door. The way behind it is drawn as reachable.

## Round r1
- F005, fixed: the two columns on the terrace are drawn as small closed walls (wall-t22a7d, wall-t64252), with no floor inside. Nothing else changed.

## Run of 2027-01-01, round r0
- ticket-2026-12-31, followed: the outer wall of the low terrace (wall-tb9d71, one line from the west end of the ledge round the arc to the east end) has data-unreached="1" and shows pale in the preview. Nothing else in the drawing changed: the ledge, the walls of the hall and the floor are as they were, and there is no arrow.
- The question how people get between the hall and the terrace is settled: they do not.
- Handoff: the terrace entry gives the new reason, and the old note about an arrow is gone.

Unsure:
- The two columns on the terrace keep full lines, as the remark names the outer walls only. F-03 by itself would make them pale too. This sandbox does not show the other maps, so whether they look alike there is for the zone review.
- Where the pale wall meets the ledge, compose leaves a dark end of about 1 px at (971, 1118) and (1077, 1118). It comes from compose's join, not from the drawing, and shows only when zoomed in.
