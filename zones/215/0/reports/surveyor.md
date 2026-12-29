# Survey of 215/0, Abyssea - Attohwa, round r0

## Trim

One trim, `land`, taken over from the original (7/0). It shows both plains, the tunnels, the chasm with its bridges, and Parradamo Tor. All 24 cuts of the original stay as they were. Four `notfloor` operations are new; they remove nothing themselves, but the cuts then sit on the ground below.

| what | why | taken out of the count |
|---|---|---|
| the plane at -40 in the chasm, three boxes, heights -41 to -35.8 | An invisible collision plane: straight-edged, no ground drawn on it, rock going on down to about -75 to -115. The boxes also take the feet of the cliff faces that stand on it. | 488.0 square map units |
| leaf tops of the plants `_objd1_h` to `_objd6_h` | Canopy tops are no floor. | 519.3 square map units |

## Cover

| | visible |
|---|---|
| the original's trim, unchanged | 94.37%, failed |
| with the plane marked | 95.70%, failed |
| with the leaf tops marked too | 98.03%, passed |

The pass is narrow, and it rests on these two decisions: together they take 1007 square map units out of the count, about 7% of the target. What is still hidden is mostly ledges on the chasm's cliff faces and ground under boulders.

"Floor no picture shows" lists five places. All are the plane at -40.

## Gone exits

The original's three exits are gone. The tunnels that led to two of them are closed but can still be walked up to their ends, and they show. The cuts for the tunnel east of G-6 (227.7 to 250, 202 to 214) have no floor under them here. They do no harm and stay.

## Remarks and findings

None this round.

## Unsure

- Whether players can stand on the plane at -40 after a fall. The data marks it as reached. If they can, it is floor by the letter, and the three boxes should go; the cover then fails.
- The traced lines along the chasm are fewer than with the original's trim. The original's drawn edges should be kept.
