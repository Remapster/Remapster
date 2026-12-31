# Report of the reviewer, 174/2, review r1 (ticket for W-08)

F003 (the rock in the low cave at K-8) is fixed. All 8 cells of this review looked at; no new finding.

- **W-08:** all twelve free-standing rocks, wall-1 to wall-12, have a closed outline with paper inside. In r0 a search of the height map found no other one without an outline.
- **more-rock-shoulders:** followed, checked point by point in r0; those lines have not changed since.

## Routes

- Cape Teriggan (G-2) to the fork at H-4, by G-3 and H-3: clear.
- H-4 by H-5, G-6 and F-6 to the west passage to 174/16 (F-7): clear, past three outlined rocks.
- F-7 by F-8, E-9, F-11 and F-12 to the west passage to 174/1 (F-13): clear.
- F-12 by G-12 and H-12 to the east passage to 174/1 (H-13): clear.
- H-12 by H-11, I-11 and J-11 to the east cave (K-11): clear, a dead end closed by its wall.
- I-11 by I-10, I-9 and H-9 to the middle passage to 174/15 (G-9, G-10): clear; the narrow doorway reads as open.
- G-9 by G-8 to F-7: clear.
- I-9 by I-8, I-7 and I-6 to H-4, with the loop round the pillar at J-6 and J-7: clear.
- I-5 by J-5, K-6, K-7 and L-7 to the low cave (K-8), and on to its passage to 174/16 (K-9, J-9): clear; the rock at K-8 is now shown, with floor on both sides (walked again in r1).
- K-8 by L-8 and M-8 to the end cave (M-9): clear, a dead end closed by its wall.

## What I am unsure of

- **Rock shelves along the walls (W-05).** The height map has shelves with no line. At nine ramps one runs about 26 to 36 px along the wall opposite the shoulder, 1.7 to 2.9 yalm high; an example is (1037, 598) to (1035, 624). Their width is mostly 10 to 13 px, up to about 20 px at the upper end, where the drop is lower. In the low cave there are two, near (1385, 1010) and (1445, 1002), about 11 to 15 px wide and up to 2 yalm high. W-05 leaves out a shelf up to about 2 yalm high and no more than 10 px wide, so these are at or just over its limits. The game map draws none, no way depends on them, and the remark on these ramps does not name them. I raised nothing; an editor may want to decide it for all of them alike.
- **The rock in the doorway of _4u0**, at (903, 1170): the handoff says it is about 11 px across, but the height map shows level ground there, at 10.4 to 10.6 yalm. Either way nothing should be drawn: an outline would shut the doorway.
- **The low stones** at (1004, 403), (1132, 531), (1260, 876) and (1397, 1075): by the heights people can step or walk onto them from at least one side, so I agree that they have no outline.

## The tools

- lint, reach, doors, labels and leaders found nothing.
- drops lists 35 short steps with no line, the tallest 1.8 yalm and the longest 3.3 yalm long (handoff small-rock-steps). I checked some of them against the heights, not each one, and raised none.
