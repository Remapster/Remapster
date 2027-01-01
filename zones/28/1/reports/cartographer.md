# Sacrarium, map 28/1, round r0

This run is for a regeneration ticket: ways closed by rubble had no wall line. There were no remarks and one finding.

## Changed in this run

- F002, fixed: a wall line now closes each of the three ways at its heap of rubble (E-01): the north corridor at y 764 (G-6), the northeast one at y 890 (I-7), the southeast one at y 1290 (I-10; the ticket says about I-11).
- Each is one line with the corridor's two side walls, so that the corners are clean. Three traced ids went into their neighbours by this: wall-t1fa33, wall-tbd478, wall-t6e919. No side wall moved.
- The floor and the paler walls behind stay (F-03). The handoff now says that the ways are shut on purpose.
- The stones are the decorator's (F003). Nothing else in the drawing changed; what follows is from the run of 2026-12-27, brought up to date.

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
- The line stands on the heap where the floor people reach ends, not at the heap's foot, which lies up to 25 px nearer.
- The free ends that lint lists are the partitions' ends and the places where the data stops.
- lint's gaps of 5 px are the jambs of the narrow doorways.

## Unsure

- The shaft: pit or hole. The 3D view shows no floor at its foot, but the ladder could lead on by a script.
- The rubble corridors in the northeast and southeast and the floor behind the south door are missing on the game map. They follow rule F-03; a remark can leave them out.
- Whether the partitions, at the full width of a wall, are too strong beside the plain halls of the game map.
- The stones of 28/2 are not in this folder, so whether its closed ways have their line at the same spot of the heap could not be compared (Z-01).
