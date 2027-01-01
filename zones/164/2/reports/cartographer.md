# Report, cartographer, 164/2, r0

This first part and "Round r1" are from the run of 2026-12-27. The newest run is at the end.

**Drawn.** All floor of the data: halls, cells and corridors as built floor with straight walls, the caves as natural ground. The brief lists no rooms, so the cells are floor with walls. All floor is on floor-L0 except the cave platform (floor-L1). The outlines were redrawn along the traced lines and the texture map; where one drawn line covers most of a traced one it has that line's id.

**Moved or left out on purpose**
- Neighbouring cells share one wall line (up to 2 px off).
- Pillars, furniture, crates, huts and low stages are left out, also the thin rock at (1075,1118).
- The slab at -3 yalm gives no floor, so the brief's passages at (736,1088) and (853,896) are not drawn as passages.
- Past the exit and the south gate the sides are set to solid (`data-covered="no"`), as the same corridor goes on.

**More than the game map.** The corridors in the north, the east corridor and its hall, and the two square halls.

**Unsure**
- The map ends at the zone line (1184,640); the corridor's last 64 px in the data are drawn as the way past the exit.

# Round r1

- F001, fixed: the tunnel behind the gate _mkg is a closed stub, floor of this map to the end of the data, with natural walls joined across its end. Nothing else was changed.

# Run of 2026-12-31, round r0

Four remarks were new; all four are carried out as written. No findings were open. Nothing else was changed.

- gate-ways-covered: floor-9 and floor-13 have `data-covered="yes"`; the preview shows their sides dashed. Shapes and open ends are as they were.
- gate-hall-corners: the two corners at the gate in the south hall and the two in the north hall are slanted, walls and floor. The openings stay x 986 to 998.
- two-cells-one-wall: the north-east cell ends on the corridor wall at x 986, the south-west cell on the one at x 870. Their own walls there are gone; the doorways are as they were.
- platform-notch: the ledge has the six points with the notch, and only the planks are laid floor. The ground behind them is natural floor, one piece with the tunnel (floor-16).

**Unsure**
- The ways past the gates _4kx (928,704) and _4kv (864,1215) keep solid sides, as the remark names only the other two. In 3D a gate stands across each of them too, so E-02 may ask for dashes there. An editor or the reviewer should decide.

**Checks.** `svgq.py finish` finds the exit and the ways open. Its doors and drops are not clean. The ten stubs are the door posts of the cave mouths, which were there before. I did not go through each door and drop it lists again; those at the changed places are no mistake (gates left open, and the planks' cut-away on the height map).
