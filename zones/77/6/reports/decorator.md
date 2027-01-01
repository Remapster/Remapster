# Report of the decorator, 77/6, round r0

This run is for the regeneration ticket. The drawing of the last run stays; only the pillars below are new.

- ticket-2026-12-31 and F001: done. The four round pillars of G-3, I-5, L-8, I-11 and G-13 (20 in all) are drawn like the hall pillars, without a base. Each was checked against the texture map and the height map.

## Drawn

- Stairs: the eight flights between the west (4 yalm) and the east (0 yalm), in H-4, H-5, G-6, F-7, F-9, G-10, H-11 and H-12. Nine lines each, 5 px apart.
- The three large halls (E-5, E-11, I-8): four low bases with three pillars each, round the central pillar. All three halls have the same drawing.
- G-3, I-5, L-8, I-11 and G-13: four round pillars each, the same circle as in the halls.
- K-7 and K-9: the round base with its pillar and three posts. K-9 is K-7 mirrored, as in the data.

## Not drawn

- Water: the data has none.
- Labels: no game map, exit or named place gives a text.
- One-way arrows: `stops.geojson` is empty and all levels are joined by stairs.
- The pattern of the floor, and the small pillars along the walls of corridors and halls.

## Unsure

- Whether people can step onto the low bases. The height (about half a yalm) and the floor data say yes; nobody has tried it in the game.
- Whether the small pillars beside the walls should be shown. They were left out to keep the shapes plain.
- Whether the pillars at the corners and free ends of the partitions, in eight other rooms (G-5, I-6, G-7, E-8, K-8, G-9, I-10, G-11), should be drawn too. They are the same pillars, but the ticket does not name them and they would lie on the wall lines. See `partition-pillars` in the handoff.
