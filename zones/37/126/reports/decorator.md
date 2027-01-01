# Decorator, Temenos 37/126, round r0

There were no remarks and no findings.

Drawn: 24 columns (8 in the north hall, 12 in the central hall, 2 in each corner hall) and the inner ring of the platform in both six-sided chambers. Positions come from the texture map and the 3D views.

Left out on purpose:
- Labels: there is no game map, and the data names no place here.
- Water: the data shows none.
- Stairs and red arrows: the slopes are smooth ramps, and each ledge has a way back up in its hall.
- The pale inlaid lines of the floors: pairs of thin lines would read as covered ways or low walls.
- The small ornaments on the walls and the false doors.

Unsure:
- Whether the editors want names for the halls. If so, somebody has to supply them.
- Whether the inlaid lines of the central hall should be shown.
- Whether players can drop into the shafts (the cartographer's question).

# Round r1

The floorplan changed only in the two six-sided chambers: the slopes round the shafts are now floor, and the pit is smaller. Nothing drawn in the decor touches a change, so `decor.svg` and `labels.json` stay as they were. In `handoff.json` the entry on the shafts now cites the cartographer's new entry, shaft-is-pit.

# New run, round r0 (regeneration ticket)

No remarks and no findings for the decorator. The west and east gates of the central hall are now shut with a wall line each (remark shut-gates, for the cartographer). I compared the decor with the new floorplan in the preview and over the texture map: no column or ring touches the new wall lines, and the columns still stand on their marks. `decor.svg`, `labels.json` and `handoff.json` stay as they were.

`svgq.py decor-check` lists the eight columns of the north hall as lying on a ledge. That is meant: they stand on the rim (handoff entry columns).

The three points under "Unsure" above are still open.
