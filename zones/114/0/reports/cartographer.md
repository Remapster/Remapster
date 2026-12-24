# Eastern Altepa Desert, 114/0, round r1

## This round
- F001: floor-1 now has a hole for the oasis pond, along the traced shore. I had missed the brief's section on water in r0. Nothing else changed.
- Not checked: whether the hole matches the decorator's `pond.garidav`, as `decor.svg` is not in the sandbox. The points are in the handoff entry `oasis`.

There are no remarks.

## Drawn
- One floor of natural ground inside the ring of cliffs, as the game map has it, with the wall line along the cliffs in the data. The traced lines had many gaps there, so the ring is redrawn by eye from the texture map, the height map and the traced lines. It has new ids, not the `wall-t` ones.
- The short ends of cliffs outside the ring, as on the game map.
- Four built, sunken courts, open where they rise to the desert.
- The seven tunnels to the exits as covered ways. The game map does not show them.
- Five steep sand pits as ledges, and an arch for each of the two high dunes.

## Moved or left out on purpose
- Ground outside the cliffs is left out, though the data counts it as walkable.
- Three tunnels are shifted by up to about 10 px, so that their dashes do not lie on a cliff line. The three natural mouths and the court gates are wider than in the data.
- Traced lines at the ends of terrain pieces (north-west and east), the closed stub south of the middle court, the pond's edge, the tent and the boulders are not drawn. The last three are for the decorator.

## Checks
- `svgq reach` reports exit z366 as cut off, because the cliff line crosses its tunnel. The tunnel runs under the cliff. The entry is marked as meant.
- `svgq lint` lists loose ends: the cliffs that run on outside, and the open ends of the courts.
- `measure drops` still lists many drops. I looked at the tallest ones only: they are palms at the oasis, ground outside the ring and rock over the tunnel mouths.

## Unsure
- Whether players can get to the ground outside the cliffs.
- Whether the four tunnels that lie under the open desert read well across the floor, and whether their straight ends without a fade are acceptable.
- Whether the five pits should show: the game map leaves them out.
- The floor in the courts is drawn as natural ground because sand covers it; it could also be laid floor.
