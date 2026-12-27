# Review r0 of map 56/7 (Periqia)

One finding, medium, for the cartographer: on the finished map `ledge-19` reaches the south wall and closes the stairs off from the south loft (I-7/a4). In `drawing.svg` it stops 6 px short, and compose closes a gap of that size. `svgq.py reach` did not report it.

Looked at and not raised:

- The five loose ends lint lists are the ledges of the ramp chambers. They run out where the ramp begins.
- Door _1kq is open; the walls the check names are the tunnel's own sides. Door _jkj lies in the rope bridge, which is drawn whole.
- The drops without a line that `measure.py` lists are boulders, rock at the foot of walls, wreckage and slopes, by the list and the pictures. I did not look at each in 3D.

Unsure:

- The ledges of the west cave have no one-way arrow. No source here says whether players can jump down, so I followed the decorator's reason.
- The game map draws a wall at (1144, 928). The map is open there, as the data has a gate with a way through.
- The game map shows no lofts in the store cave. They are drawn from the data, as floor people walk on.
