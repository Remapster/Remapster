# Review r0 of 182/112, Walk of Echoes

No findings. All 32 cells were looked at.

## Routes

The map has no exit through its rim and no named place, so the walk goes from end to end.

- First platform (J-4) to the court: I-4, I-5, I-6, I-7. One way, two flights with a landing. The bar across it in the height map at (1216, 574) is an arch overhead (3D view); the way is rightly open.
- Court to the basin: I-8, H-8, G-9, F-9. Open all the way, round both pillars and the trees.
- Court to its broken stubs: G-7, H-7 to I-7, H-9, H-10. Each ends at a wall line, and the texture shows each broken off there. The pockets beside the two ramps are floor in the data and in the 3D view.
- Basin to the last platform (E-13): E-9, E-10, E-11, E-12. Two flights with a landing, open at both ends.
- Last platform to its broken stub: F-13. Closed at the break.

## Tools

- `lint`, `doors`, `labels`, `leaders`, `decor-check`: nothing found. `reach` lists one island, meant (closed-rim): it is the whole arena.
- `drops` lists 24 spots beside walked floor, up to 2.1 yalms. By their places in the height and texture maps they are plants on the earth patches and ornaments on the rim, no ledges.
- `stops.geojson`: the four long drops lie on the unseen planes under the void, and the short one on the broken rim. No arrow is needed.

## Unsure of

- The other platforms and islands across the void are left out. The data has no floor on them, so F-04 and T-06 speak for it. The broken stubs point at them, so an editor may want them pale (F-03).
- The basin's edge is a full wall line. W-12 asks for one round a hollow with water that the brief lists, S-04 for a thin edge round a basin inside the floor. I took W-12.
- The small earth patches at (1012, 1048) and (925, 1332) are drawn as laid floor, only the large one at G-10 as natural ground. I let it stand.
- There is no game map to compare with, and T-07 (arenas of one shape are drawn alike) could not be checked: the zone's other maps are not in this folder.
