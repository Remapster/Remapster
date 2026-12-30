# Decorator's report, map 34/16, round r0 (regeneration ticket)

There were no remarks and no findings for the decorator. `decor.svg` and `labels.json` are unchanged.

## What changed under the decor
The openings in the five towers are now light shafts, no longer dark pits (light-shafts-not-brown). In the preview all twenty show the colour of the land outside. The decor lays nothing in them, and the machine's square stands clear between them in each tower.

## Drawn
- Landmarks: the core of the machine in each of the five towers (a square), and the ring in each of the five hexagonal chambers (a circle). Both have the paper colour inside. The game map does not draw them; they are added from the texture and the height map.
- Stairs: two flights in the central corridor, three lines each. The steps are narrower in the game than the lines.

## Not drawn
- Water, gold buildings, woods: the game map shows none.
- Labels: the game map prints no name but the title, and the brief lists no exits, so `labels.json` is empty.
- One-way arrows: `stops.geojson` has no drop on this map. An unseen wall runs along the whole edge of the balcony, so the question of the last run, whether people can drop there, is settled (`balcony-no-arrow`).
- The ramps in the chambers: the last run found no steps there in the texture or in 3D.

## Unsure
- The game map has a second hexagonal chamber at each tower that the data lacks (`second-hexagon-chambers`).
- Whether the editors want the machines and rings, which the game map leaves out.
