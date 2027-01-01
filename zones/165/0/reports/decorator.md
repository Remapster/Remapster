# Throne Room, 165/0, decorator, r0

This run is for ticket-2026-12-31: the cartographer closed the corridor behind the west door with a wall at x 440. The decor and the label needed no change for it: nothing of them lies in the corridor, and a closed way gets no name or arrow. Only this report and the handoff `west-way` are new.

There were no findings, no remarks for the decorator and no game map. Everything drawn comes from the texture map, the height map and the 3D views.

- **Stairs**: two flights on each walk, west x 668 to 680 and 730 to 760, east x 1272 to 1302 and 1352 to 1364. Fewer lines than real steps (F-08).
- **Arena floor**: the low round relief in the middle, traced from the height map and simplified, as thin lines without fill.
- **Braziers**: the four beside the two doors, as small circles.
- **Label**: Castle Zvahl Keep, where compose put it, on two lines between the grid lines. No area is named, as neither the game map nor the data names one.
- **Water, arrows**: none. No water shows, and the data has no one-way drop.

## Unsure

- Whether the editors want the arena relief on the map, as no game map shows it.
- The two braziers behind the row of small spikes in the west (x 640) are left out: there is no room for them between the lines.
- The spikes on the rim are not drawn. They stand on the wall, and its line says enough.
- Whether the game carries players from the west door into the battle on 165/101. The data here shows no such jump, so none is drawn. See `west-way` in the handoff.
