# Sacrarium, map 28/1, round r0

There were no remarks and no findings. The whole floorplan is new.

## What is drawn

- The corridors, the chamber and the six halls, all with built walls on the traced positions. Pilasters and small nooks are left out.
- The walls beside the three stair pairs, which the traced lines lacked, joined straight on.
- The partitions of the six halls, one line each along the middle, with a gap at each of the 18 doors. The game map shows only the square halls.
- The doorways into the halls and the door _0s0 at their true width, narrower than the corridors.
- The ways on: to Misareaux Coast as far as the game map draws it, and two short pieces to map 28/2. All three are set to solid sides, as on the game map.
- The ladder shaft, as a pit.
- Four pieces of floor nobody reaches, with paler walls: behind the three rubble heaps and behind the closed south door.

## Done on purpose

- No rooms. The six pieces that brief.md calls floor behind a door are the strips under the partitions, checked against walkable.geojson. The inside of each hall is main floor.
- The chamber's stepped corners are cut at 45 degrees, as on the game map. Its north wall lies 2 px further north than traced, so that wall and door are one line.
- The posts of the partitions are left out.
- Rubble has no line; the decorator is told where it lies. The drops that `svgq.py finish` still lists are on the rubble.
- The free ends that lint lists are the partitions' ends and the places where the data stops.
- lint's gaps of 5 px are the jambs of the narrow doorways.

## Unsure

- The shaft: pit or hole. The 3D view shows no floor at its foot, but the ladder could lead on by a script.
- The rubble corridors in the northeast and southeast and the floor behind the south door are missing on the game map. They follow rule F-03; a remark can leave them out.
- Whether the partitions, at the full width of a wall, are too strong beside the plain halls of the game map.
