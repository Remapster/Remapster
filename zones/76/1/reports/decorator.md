# Report, decorator, map 76/1, round r0

The regeneration ticket is about the doorways, which are the cartographer's. They are 8 px wide in the new floorplan. No stair line and no landmark touches them, so nothing in `decor.svg` or `labels.json` changed this round.

- **platform-stencil**, already done in the last run and still right: the teleporter platform is the stencil `teleporter-aht-urhgan`, upright, 20 px square, its middle at (1024, 960). The old `platform` and `platform-disc` are out; the stencil has the id `platform`.

The preview of the whole map was looked at beside the game map, and the platform and two of the twelve flights of stairs, at (1024, 768) and (896, 960), beside the texture. `decor-check` finds nothing. There is no water and no label: the game map prints no name but the title.

## Unsure

The brief lists a way to Alzadaal Undersea Ruins at (1024, 752), set by hand. If people leave there by a teleport, the label rule of 2026-12-30 wants that name beside it, small and pale. If it is only where they arrive, it has none. The data does not say, and the texture shows no teleporter there, so no name is placed. The reviewer or an editor should decide, for all four Remnants alike.
