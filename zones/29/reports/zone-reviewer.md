# Zone review r0, zone 29

Three findings: one medium (29/1, the small islands drawn as reachable floor), two low (29/2, lines of the central land).

## Unsure of

- **The islands on 29/1.** The game map fills the islands and the central land with the same light tone on both maps. I went by the walkable floor: 29/1 has none on the islands apart from one sliver. If the editors want both maps to look like the game map, 29/2 would have to change instead.
- **"Map #1" on both maps.** Both finished maps have "Map #1" under the title, and `frame.json` has `remapster_map: 1` for both, so the titles do not tell them apart. How maps are numbered is still under discussion (E-04), so this is no finding. The editors should decide it.
- **Passages.** `passages.json` is empty, and the floors of the two maps do not meet. People probably get from one to the other by warps. Signs for warps are not built yet, so I raised nothing, and I could not check where the warps are.
- **The hills in the west of the central land.** 29/2 draws two hills as one shape, round 1000,1040, where 29/1 and the game map have a way between them. The scenery in the data of 29/2 has them joined, so I left it.
- **The pit round the central plateau** is filled on 29/1 and only two pale lines on 29/2. I take that as right, as 29/2 has no floor there.
