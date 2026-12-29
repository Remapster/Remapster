# Zone review r0, zone 30

Four findings: three for the cartographer (two medium, one low), one medium for data.

## What I am unsure of

- **The other map's land.** The game map of both maps shows the whole site. I ask for pale outlines without floor for the land that belongs to the other map: by Z-02, by F-04 (no floor in the data, none drawn), and because 30/1 already draws the island at C-8 so. F-03 says that the floor of a part nobody can reach "stays as it is". An editor may prefer to keep the floor and pale the lines only.
- **"Map #1" on both.** I cannot see here whether Remapster keeps the two under one number on purpose. How maps are numbered is still under discussion (E-04).
- **Passages.** passages.json is empty, and neither map shows a passage or an exit. The two floors do not touch in the data. If warps join them, no file here says where, so I could not check them.

## Looked at, no finding

- 30/1: the walls that shut the ways at 914,841 (G-7), 1490,979 (L-8) and 1522,945 (L-7). walkable.geojson joins the floors there, but only over the slope above a rock face; in the 3D view that face stands between the valley floor and the slope. I looked in 3D at the first and from the north-east at the other two.
- 30/2: walkable.geojson has a square of floor at 1344-1376, 800-832 (K-6) that the map does not draw. It lies alone on the hills and looks like a leftover of the data.
