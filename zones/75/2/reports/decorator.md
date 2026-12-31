# Decorator, map 75/2, round r0

One remark was new, and it is done. No findings were open. `labels.json` is unchanged.

## The remark

- **platform-stencil**: done. Each of the five teleporter platforms is now the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, with its middle at (896,1024), (1152,1024), (1024,1280), (960,1408) and (1088,1408). The ten old shapes, a square and a disc at each, are taken out. The new ids are `teleporter-northwest`, `-northeast`, `-centre`, `-southwest` and `-southeast`.

Nothing else in `decor.svg` changed.

## On the map

- **Stairs**: five flights, each about 4 yalms high, in the west, east, ring west, ring east and south corridors.
- **Teleporters**: five, each the stencil. The game map does not draw them.
- **Plinths and column**: four plinths and a column in each of the four large halls, on those of the texture.
- **Water, names, exits**: none. The game map shows no water and no name, and the data has no exit to another zone.
- **Left out**: the other floor ornaments, pillars and posts, and the rocks and towers outside the windows. The game map draws none of them.

## Checked

The preview of the whole map beside the game map, and all five platforms over the texture: each disc lies on the blue disc there. `decor-check` and `labels` report nothing. `reach` calls the whole map an island, because no exit leads out of it.

## Unsure

- The grid lines at x 960 and x 1088 run through the middle of the two southern platforms. The remark gives these places, and the platforms are there in the game, so they stay.
- Whether the plinths and the column have the shape, class and drawing layer of those on 75/1, which cannot be seen from here.
- In the preview, the last 4 px of each pale outer wall, where it meets the ledge (y 832 to 836), show at full strength. It is hardly visible at normal size, and not the decor's.
