# Review r0 of 255/0, Abyssea - Empyreal Paradox

No findings. All 67 cells were looked at; lint, reach, doors, drops, labels, leaders and decor-check are clear. The two places reach lists as meant (arena-closed) are right: the data has no exit, and wall-1 cuts the hall in two.

## Routes

The map has no exit or passage, so the walk starts on its largest floor.

- Middle of the hall (H-8) to the north door (H-7, H-6, H-5, H-4): open floor between two pillars; the rim runs across the shut door. Clear.
- Middle to the west door (G-8, F-8, E-8, D-8): the arm ends in a closed wall. 3D shows a shut door there. Clear.
- Middle to the east door (I-8, J-8, K-8, L-8): the same. Clear.
- Middle to the south (H-9, H-10, H-11): the way ends at wall-1. The crystals at its sides and the paler lines behind it say that nobody goes on. 3D shows the lattice and crystals. Clear.
- Behind wall-1 (E-9 to K-12): 201.7 square yalms of floor at the same height that nobody reaches, drawn as floor with paler lines (F-03), closed at y 1476 (E-01). Settled.

## Unsure

- wall-1 is smoothed. Measured against `reachable.geojson` it is at most 1.6 yalms off where the data has no floor inside it, about 19 square yalms in all, and 1.2 yalms off where reached floor lies past it, about 3.5 square yalms. I took that as fine, since the data's edge is only steps of its grid. Nobody has tried in the game where people are stopped.
- wall-1 looks like a built wall, though a broken lattice stands there. The style guide has no line of its own for that. The crystals explain it, but none stands at the southern tip (H-11).
- The line under the title says "Map #1 - Entrance". It comes from `zone.json`; I did not raise it, but an editor may want to look, as the map shows no way in.
- There is no game map, so landmarks and names could not be compared with one.
