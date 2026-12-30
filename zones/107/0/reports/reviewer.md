# Review r0 of South Gustaberg (107/0), regeneration ticket #195

All 49 cells of this review looked at. No new findings, none open.

## The three remarks

- **lighthouse-broad-base**: followed. Tower and base have the points the remark gives, the band is gone, wall-11 is covered. The arch with its steps, the west part and the east wall stay in sight.
- **vomp-hill-region-type**: followed. Region type, one line, no leader. Its middle is 1 px above the place given, which keeps the p off the grid line at y 960.
- **banner-bastok**: followed. Full size at (1409, 323), on empty paper, its words between two grid lines, clear of the names, the arrows and the sea.

## Routes

- North Gustaberg (E-6) to Dangruf Wadi (D-9), by E-7, E-8, E-9: open all the way, free floor between the pits.
- North Gustaberg (E-6) to the road junction at G-8, by E-8, F-8: open, the road leads the eye.
- North Gustaberg (H-5) to Bastok Markets (J-7), by H-6, H-7, I-7: open, steps at the gate.
- Junction at G-8 to Bastok Mines (L-8), by H-9, I-10, J-9, K-9, K-8: open, steps at the gate.
- K-9 to Morhen Lighthouse (M-10), by L-9, L-10: open; the road ends short of the lighthouse, as on the game map.
- Up Vomp Hill (H-8 and J-8, then J-8, then I-9) and up the hill at K-10: each ramp's gap is open, and the line outside it is the ramp's edge.
- East coast at L-8: `stops.geojson` has drops there. Cleared up: they are the bank down to the sea, with no floor below, so no red arrow.

## Checks

- reach, doors, labels, leaders and banner: OK.
- lint, 17 loose ends: 15 at the hills' ramps, 2 at the open ends of the coast. All meant.
- decor-check, 3 places: tower and base lie on walls of the chamber, as the remark asks.
- drops, 193 with no line, the tallest 4.7 yalm: I read the start of the list and looked at the cell pictures, not at each drop.

## Unsure, for the editors

- **The lighthouse** hides part of the chamber's floor. On its right only a narrow strip of the chamber shows between base and east wall; it is small at normal size.
- **Vomp Hill** stands beside its hill, not on it as on the game map. `labels` notes the distance. The remark asks for this place.
- **The banner** stands farther east than on the game map, where our name Bastok Markets now is. `svgq.py banner` lists other places only farther north; I did not search every px for a nearer one.
- **The coast** north of y 896 and south-west of about (1291, 1461) has no data and follows the game map by eye.
