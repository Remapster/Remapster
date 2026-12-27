# Zone review r1, zone 29

All three findings are fixed. Nothing new.

## Unsure of

- **The islands on 29/1** are now pale and without floor, while the game map fills them with the same light tone as the central land, on both maps. I went by the walkable floor. An editor who wants both maps to look like the game map would have to say so.
- **The home point and the geomagnetic fount.** The brief of 29/1 lists them at 672,1036 and 428,1328. Those px lie on walkable floor on 29/2 and far from any on 29/1, so I take them to belong to 29/2. The brief of 29/1 seems to give them to the wrong map: worth a look in mapgen, as their markers would stand on land without floor there. I do not have the brief, only the cartographer's words on it.
- **"Map #1" on both maps.** Both finished maps have "Map #1" under the title, and `frame.json` has `remapster_map: 1` for both, so the titles do not tell them apart. How maps are numbered is still under discussion (E-04), so this is no finding. The editors should decide it.
- **Passages.** `passages.json` is empty, and the floors of the two maps do not meet. People probably get from one to the other by warps. Signs for warps are not built yet, so I raised nothing, and I could not check where the warps are.
- **The hills in the west of the central land.** 29/2 draws two hills as one shape, round 1000,1040, where 29/1 and the game map have a way between them. The scenery in the data of 29/2 has them joined, so I left it.
- **The pit round the central plateau** is filled on 29/1 and only two pale lines on 29/2. I take that as right, as 29/2 has no floor there.
