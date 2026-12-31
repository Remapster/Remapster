# Survey of 292/103, Reisenjima Henge, r0

## Trim

One trim, `arena`: a single clearing on one level, 371 to 379 yalm, with no rooms and no exits.

- `cut` above 3 yalm: the crowns and stems of the bamboo. The crowns hid 27% of the reached floor. The undergrowth along the rim stays.
- `keep` the ground meshes: the slope behind the clearing rises more than 3 yalm over it, and the cut alone would have ended it in an edge that is not there.

Tried and not used: removing the bamboo by name. It also took the undergrowth on the west side, which is in the same objects.

Cover: passed, 99.99% of the reached floor is visible. One patch no picture shows, 32 map units² at 530,850 px: ground under the rock in the northwest, which nobody reaches.

## Wall lines

The preview has none, and three other tracing settings brought none. The clearing ends at an unseen wall on open, gently rising ground. No tracing setting is saved. The cartographer has to draw the rim from the edge of the reached floor; `unseen-rim` in the handoff has its corners.

## Remarks and findings

None in this round.

## Unsure of

- The rim: its place comes from the floor data only. Nothing in the 3D view marks it but the undergrowth and bamboo near it.
- The notches in `walkable.geojson`: two were probed and are not in the ground. The rest are taken to be the same.
- The rock in the northwest: the data says players reach its top (8 yalm²). If the reviewer sees it as a rock nobody gets onto, it wants a `notfloor`.
