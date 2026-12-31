# Decorator, map 30/1, round r0

There was no feedback and there were no findings.

- **Drawn**: the island at about (443, 978), which only the game map has, as an islet with paler lines (S-02). It is moved 8 px west to agree with the islands beside it.
- **Water**: none. The land floats in the air; neither the brief nor the game map has water.
- **Landmarks, trees, stairs**: none. The game map draws no landmark beyond the hills, rings and pit of the floorplan, and no trees. No stairs were seen in the texture.
- **Labels**: none. The game map prints no names, and `exits.json` is empty.

## Unsure

- `features.geojson` has two zone markers, for zone 31 at (636, 940) and zone 25 at (1764, 1105), but the brief lists no exits. No zone name is in the files, so none is written.
- The islet's exact place: the data has nothing there to check it against.
- The inner ring in the pit on the game map is left out, as compose fills the pit.
- The islet's line is thinner than that of the sunken land beside the big island: that is a wall of the floorplan, this is a decoration, and compose does not turn it into a wall.

# Round r1

There were no findings for me and no new feedback. The floorplan changed at the north valley (now two pieces), the big island's edge, the pit and the hills by the tunnel. None of it touches the decor, so `decor.svg` and `labels.json` are unchanged.

- The gap between the two pieces of the north valley gets no one-way arrow: both floors stand at nearly the same height, about 0.6 and -0.3 yalms, and the cliff between them falls to open air.
- The pit's box in the handoff follows its new outline.
- What was unsure in r0 still is: the two zone markers without an exit, the islet's place and its thin line, and the pit's inner ring.

# Round r2

There were no findings for me and no new feedback. The floorplan now draws the 15 small islands as pale outlines without floor, and the rock in the pit. None of it touches the decor, so `decor.svg` and `labels.json` are unchanged.

- **Corrected**: in r0 and r1 I took the inner ring in the pit for sunken ground. It is the top of a rock that stands free in the shaft (F007), and the cartographer has drawn it. My handoff on it is taken out.
- **The islet at C-8** (`islet-west`), which F006 names and the cartographer did not find in the drawing, is mine. The handoff says so now. It matches the pale small islands, with a slightly thinner line.
- **Still open**: the two zone markers without an exit (F005) wait for the editors. The labels follow once `exits.json` has them.

# Regeneration run, round r0

- **west-islet-line and F008, done**: `islet-west` has the same line as the other pale islands, such as wall-34: class `rm-s-wall` with `data-unreached="1"`. Its shape and place are as they were. This settles the thin line noted as unsure in the earlier rounds.
- **Looked at**: the preview of the whole drawn map beside the game map. The pale edges of the cut-off land, the two mended island outlines, and the six jumps with their key ask for no change in the decor. There are still no labels, so none lies on a jump.

## Unsure

- The islet's line is a little more even in width than its neighbours', as compose varies only the cartographer's walls. It shows only when enlarged.
- The islet's exact place still rests on the game map alone.
- The two zone markers without an exit (F005) still wait for the editors.
