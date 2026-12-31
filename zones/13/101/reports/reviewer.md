# Review r0 of 13/101, Mine Shaft #2716

One finding, low: a 2 px jog in the hall's outline (K-5). All 38 cells looked at.

## Routes

The map has no exit, passage or name, so the walk starts on its largest floor, the hall.

- Hall to the south-west tunnel's end, by J-7, J-8, J-9, J-10, J-11, J-12, I-12, H-12, G-12, F-12, E-12, D-12, D-13: open all the way. The gate at F-12 reads as an opening. The way ends at a wall; in the 3D view the tunnel is open there, but the model stops and the data has no exit.
- Hall to the furnace, by J-6, J-5, J-4: open. The step up to the north part is 1 yalm and rightly has no line.
- Hall to the west ring, by I-6, H-6, G-6, F-5, E-6: closed at x 1165, where the 3D view shows a rope fence and the data an unseen wall. Behind it the lines are pale. The gap in the ring's south-west is real.
- Hall to the east platform, by K-5, L-4: closed at the rope fence across the ramp, pale behind it.
- Hall to its three tower corners, by I-5, I-7, K-7: each ends at a line. The 3D views show a closed lattice gate at each; at the two southern ones the data has an unseen wall too.

## Checks

- reach: three islands, all named in handoffs, and the reasons hold. doors: the one door is open. labels, leaders: none to check.
- drops: the places beside walked floor are crates, fallen things and the low stage. None needs a line.
- decor-check: the furnace's fill touches wall-1 at its front. The floor and its wall stay whole there.

## Unsure, for the editors

- West ring: `reachable.geojson` counts it as reached, though the fence stops people both ways. If a fight starts there, its lines need full strength.
- Tower gates: if they rise in the fight, they need openings or markers. The floors inside the cages are left out, while the two decks behind the fences are drawn pale.
- East platform: it is drawn whole, though the floor data covers only its first part (F-04).
- Furnace: T-06 speaks of scenery that the game map draws, and here there is no game map. It is real, stands at the floor's edge and helps, so I left it.
- `stops.png` calls the planks just before the furnace out of reach. I saw nothing that stops people there.
- Gate `_0d2`: whether it gets a marker.
