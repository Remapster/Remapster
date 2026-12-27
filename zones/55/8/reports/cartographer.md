# Ilrusi Atoll, map 55/8: cartographer, round r2

## This round
- F004, fixed: the low shore in the south-east no longer fades out like a passage. It goes on to its real end at the rock, near y 1300, and is closed there.
- F005, fixed: each of the four wrecks has a line across the ship at the edge of the stern deck, open at the broken stairs.

## Earlier rounds
- F001 (r1), fixed: the plank way to 55/5 is open.

## Drawn
- The islets, shores, caves, boulders, four wrecks and plank bridges, all on `floor-L0`. The rock is natural, the wrecks and planks are built.
- Ledges where the rock mounds at the cave mouths stand over the shores, and in the two round cave chambers, where the climb winds round a rock.
- Six ways out by plank, cave or shore, which fade out, plus the shore behind the rock arch.

## Changed or left out on purpose
- The four wrecks share one outline, turned to fit each. Rails, masts and the fore deck have no line; the stairs are in the handoff for the decorator.
- The traced lines served as the guide. The outlines were redrawn with fewer points, so they have new ids.
- The upper-level pieces in the brief are mounds, rails and driftwood over the same way, so there is no `floor-L1` and no hidden wall.
- The sea rocks near (810, 1060) and the loop of the rock arch are left out.
- `svgq.py doors` reports a wall through four doors (_1jr, _jja, _jjb, _1jp). Those walls are the boulders and tunnel sides that the wide boxes of the driftwood barriers reach into. The way between them is open.

## Unsure
- The east and south shores are drawn whole, past the edge of this map's walkable data, because the game map outlines that land. The style guide (F-04) could also be read as ending it at the data.
- The shores under the mounds are reached only by dropping. Their lines are at full strength, as on the game map. Whether players can really drop there was not checked in the game.
- The shore behind the rock arch is not on the game map. It is drawn with half-strength lines and could be left out.
- The fore deck of each wreck also lies about 3 yalms up, without a line. Its stairs take up nearly the whole width, so only short stubs would be left.
- The stern line crosses the narrow side galleries, where there is no drop, so that it meets the hull.
