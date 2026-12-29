# Survey of 96/1, Fort Karugo-Narugo [S], round r0

No feedback and no findings were open.

## Trims

- **field**: the ground of the whole map. Everything more than 3 yalms over the floor is cut. Three more cuts, each at a fixed height, open the tunnel to exit z2o2 in the east. Two take away what was left of the gate decks beside the road.
- **gate-decks**: the paved decks on top of the three gates, which lie over the road. Ten boxes cut away the rest of the map, because it gave 682 stray wall lines; now there are 9.

The cover passes: field 100.0 %, gate-decks 99.6 %, all reached floor 100.0 %. "Floor no picture shows" is empty; before, it listed the eastern tunnel.

## Unsure

- **Gate decks.** They count as reached floor in the data, but I found hatches and no stairs, and the game map does not draw them. I kept them as floor. If the editors see them as roofs, the gate-decks trim can go and the decks become `notfloor`.
- **Eastern valley.** The data says nobody reaches it, yet exit z2o2 lies behind it, and the game map leaves it out. I did not find what stops the path.
- **Wall lines.** The gate decks get only a few short lines, so their outline is to be taken from the picture. The eastern valley and the western valley have few lines too, as the data reaches neither.

## For the maintainers of mapgen

`mg extract walls --preview` stops with an IndexError in `ray_tracer.py` when a trim holds only objects saved by `keep` under a cut of the whole map, also with `tracers` set to `city-wall-tracer`. That is why gate-decks uses boxes.
