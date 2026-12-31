# Decorator, 52/2, round r0

## Feedback
- bushes-not-trees: done. All 30 thickets are `data-tree="bush"` now. The four mountains stay.
- drop-arrow-f6: done. A red one-way arrow (drop-islet-west, K 0.5) crosses the new ledge at (728,734), pointing west. drop-islet stays.

## Also changed
- The outlines of thicket-m-1, -2 and -17 moved by a few px, at most 9. Before, thicket-m-1 got no bush of its own and one bush touched the name Mamool Ja Training Grounds.

Water, tent, pool and all labels are as they were.

## Unsure
- compose scatters the bushes anew for the whole map when any outline changes. This spread was picked from 26 tries; a later change can again leave a small thicket empty or put a bush close to a name.
- Bushes stand up to about 35 px from the middle of their thicket, and some reach past its outline. The bush at I-8 (1150,1035) stands partly behind the northern mountain.
- The drop at ledge-t1ce37 (drop-islet) rests on the height map and the simulated walker, not on a try in the game.
- Three exit names stand on the sea, as the islet has no room for them.
- The sea's edge at the north-east and east, past the ends of the drawn coast, is a guess.
