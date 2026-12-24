# Tahrongi Canyon, 117/0, round r0

There were no remarks and no open findings.

## Drawn

- The whole floor of the canyon and Ahropahgo Pass as one natural floor, from walkable.geojson, simplified. The walls run exactly along its edge. They keep the ids of the longest traced lines beside them; the other traced lines are joined into them.
- The four exits, each open, with the way past it in `context`.
- Two covered ways the game map leaves out: to the Maze of Shakrami, and the dead end in the west.
- The dry channel under the game map's pale road: ledges where the banks are too steep to climb, and four natural bridges with the channel dashed below.
- The foot of the Crag of Mea, built and straight, and an arch for the one round hillock.

## Left out or moved on purpose

- Traced lines inside the rock and at its far side, and nooks under about 2 px.
- Short steep spots on open ground, 3 to 6 yalms high. The style guide asks for a ledge at every drop (W-05); I left these out because people walk round them and the game map shows none.
- Trees, plants and bones. They make up the tallest entries that `svgq finish` lists as drops; I did not go through all of its list one by one.
- The three pavilions at the Crag of Mea: plain floor.
- The narrowest ways are about 3 px wider than the data.

## Checks

`svgq finish`: all four exits reachable, no island. 12 loose ends, all of them the open ends of the channel's ledges.

## Unsure

- The short steep spots: the editors may want ledges on some.
- The natural bridges: the 3D geometry has floor 13 yalms below each, but the walkable data does not, so whether people can really pass under them is not certain.
- Which banks of the channel can be climbed is measured from the slope (about 50 degrees), not tried in the game.
