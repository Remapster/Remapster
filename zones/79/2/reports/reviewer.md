# Review r0 of map 79/2, Caedarva Mire (regeneration ticket)

All 108 cells asked for were looked at. There are no new findings. Two low ones stay open.

## What the ticket asked for

- **Bushes in place of hills**: done. No hill or mountain stencil is left; 82 bushes stand in clumps, close to the clusters of the game map, clear of walls, dashed ways, names and arrows. Two clusters have none, as the names of z27c and z27a lie there. The remark goes before F009, which had asked for the two mountains.
- **Numbers of the exits**: Map #3, #5, #7, #9 and #12 each stand under their own name and touch nothing. The tightest is Map #9: about 6 px to the bush below it.
- **The signal tower** is on other maps, not on this one.

## Routes

- z27g (Map #3) to z27e (Map #5): G-6, F-6, F-7, G-7, G-8. Tunnel, two one-way drops, tunnel. Clear; both arrows lie on the drops that stops.geojson has.
- z27a (Map #9) to z27s (Map #7): H-8, G-8, G-9, G-10. Over the drop at one-way-3, then south past the springs to the tunnel. Clear, but for the arrow of z27a (F011).
- z27a to z27q (Map #12): H-8, H-9, H-10, I-10. Tunnel, east basin, tunnel. Clear.
- z27c (Map #5) to the west basin and G-10: G-9, F-9, G-10. Clear; its arrow points at the name it shares with z27e, about 95 px off (F010, accepted).
- G-10 to H-10 by the short tunnel: clear, both mouths open.
- H-10 to the camp: I-10, I-9. The narrow way north is open to the tent; the tunnel west of it fades out without a name (handoff periqia-door).

## Open

- **F005** (compose; O-1, O-13): the coasts wall-2 and wall-7 fade away with the sea.
- **F011** (cartographer; H-8): floor-12 turns west, away from the arrow of z27a.

## What I am unsure of

- **Map #5 for both z27c and z27e**: they share one name and one number. exits.json gives two different keys for their far ends, and nothing in this folder shows whether both lie on map 5 of Arrapago Reef.
- **The drops in F-6 and F-7**: the heights and the simulated walker agree that people get down and not back up. No test in the game is known to me.
- **The ground south of the basin in G-10** is left out. The simulated walker calls it out of reach.
- **The tunnel behind door _273** (I-9): the data lists no exit there.
- **Coasts under the lettering of the game map** (L-3, M-3, J-7, K-7) are partly a guess.

## What the checks print, and why it is no finding

- labels: three exit names and The Arrapago Islands lie over water; the land has no room for them, or the name is that of the islands as a whole. The arrow beside its road is F011.
- reach: z27e, z27g and the middle basin are joined to the rest by drops only (handoff nw-island).
- doors: _273, _278 and _279 open into covered ways, whose sides the check takes for walls. _271 is a gate people pass through. _274 and _275 are lids in the ground.
- lint: coasts that run out at the frame, and ledges that end in the open.
- drops: the tallest, 4.3 yalm at 841,1256, is at the spring in G-10. I did not go through the rest of the list one by one.
