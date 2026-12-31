# Review r0 of 197/15, Crawlers' Nest

Regeneration ticket: the ledge and the red arrow in the tunnel at K-8. Both are on the map as the remarks ask. All 25 cells looked at, no new finding. F001 (the red arrow at J-9 too large) is fixed: the arrow is now at 0.7.

## Routes

- Rolanberry Fields (M-8) to the crossing, by L-8, K-8: open all the way. The hook north of the crossing is a dead end that the game map draws too.
- Crossing to the middle chamber, by J-8, J-9: open, ends at ledge-1 with its red arrow down into the chamber.
- Middle chamber back to the crossing, by J-9, K-8: open, over ledge-2 with its red arrow to the east, then north. Together with ledge-1 this makes a one-way loop, and the arrows show it.
- Middle chamber to 197/16, by I-9, I-8, I-7, H-7, H-8: open, fades out at the end.
- Middle chamber to 197/17, by I-9, I-10, I-11, J-11, J-10: open, fades out at the end.
- Middle chamber to the north chamber, by I-8, I-7: open.
- Middle chamber to the west and north-west chambers, by I-9, H-9, G-9, F-9, F-8, F-7: open.
- Middle chamber to the south-east chamber, by J-9, J-10: open.
- The game map beside it: the same ways and chambers. It draws no landmark; it has neither the boulders nor the two drops.

## What I am unsure of

- **The drop at ledge-1 (1230, 1106).** That nobody can climb back is read from the heights (about 41 down to 33 yalms), not tested in the game. The step at K-8 was tried in the game, by the remark.
- **The arrow at ledge-1.** Its border still fades part of the ledge. I took that as allowed by E-09.
- **The exit to Rolanberry Fields.** The arrow points north, as on the game map, while the drawn way bends east, as in the data. I took it as right.

## The checks

- lint, reach, doors, labels, leaders and decor-check: nothing to raise.
- drops: 35 places beside walked floor with no line, 3 yalms at most, and 8 with a line just off. I compared the three tallest with the heights (one at L-8, two at H-9): small round things about 4 px wide that stand on the floor, no edges of it. I did not look at each of the others on its own.
- stops.geojson has three drops, at ledge-1 and ledge-2 only, and no unseen wall.
