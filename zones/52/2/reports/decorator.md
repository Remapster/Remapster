# Decorator, 52/2, round r1

## Findings
- F004, fixed: a small red arrow (one-way-mamook, K 0.3) points east into the islet's tunnel to Mamook. The brown arrow and the name stay.
- F005, fixed: thicket-m-5 is smaller and farther west. Its bush stands clear of the northern mountain and of the arrow to Jade Sepulcher.

## Feedback
- bushes-not-trees: done in r0. All 30 thickets are bushes, the four mountains stay.
- drop-arrow-f6: done in r0. The red arrow drop-islet-west crosses the ledge at (728,734), pointing west.

## Also changed
- thicket-m-2 moved by a few px. compose scatters all bushes anew when an outline changes, so I tried small changes until every thicket had a bush and none lay on a name. Bushes elsewhere on the mainland therefore stand differently from r0.

## Unsure
- The direction of the islet's Mamook exit rests on the data's mark alone. The marker zone_from_1 could be read the other way. A try in the game would settle it.
- A later change to any outline scatters the bushes again.
- The bush at I-9 (1175,1145) just reaches the foot of the mountain east of it.
- The drop at ledge-t1ce37 (drop-islet) was not tried in the game.
- Three exit names stand on the sea, as the islet has no room for them.
- The sea's edge at the north-east and east, past the ends of the drawn coast, is a guess.
