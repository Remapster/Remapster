# Escha - Zi'Tah (288/0), round r0

There were no remarks and no findings.

## How it is drawn

- **Floor**: one piece of natural ground, made from the walkable data by `scratch/build.py`: smoothed, thin spikes cut, whole px. The same script writes the wall lines, so floor and wall share their points.
- **Walls**: new lines, not copies of the traced ones. The traced lines are short and broken, and many are roots. I compared the new edge with the height map over the whole map: it stands where the bank rises steeply from about 2.5 to 6 yalm. The gentler slope inside it is walkable and has no line.
- **Pits**: four, each in two halves with the root across it as a bridge. The narrow halves are a few px wider than in the data, so that the fill shows.
- **Tunnels**: two low tunnels, at (1045, 908) and (725, 1267), are walkable and go down to about -7 yalm. They are covered ways, closed at the end.
- **Tree trunks**: those on the edge are round bites in it, three on the floor are closed outlines.

## Differences from the game map

- The east clearing and the way to it are drawn; the game map leaves them out.
- The two tunnels are drawn; the game map leaves them out.

## Left out on purpose

- Arched roots, crystals and all level 1 pieces: none is a storey or a crossing.
- The hollow trees' trunks on the ways at F-7, F-9 and H-11: the way runs through them, and their walls are too small to draw beside it.
- Slivers of floor on roots off the map's floor, and a strip on the great root at the east end, (1528, 1224) to (1536, 1240).
- The dark rings on the floor (see the handoff).

## Checks

- `lint` finds nothing. All markers in the brief lie on the drawn floor.
- `reach` reports one island, the whole map, because the zone has no exits.
- `drops` still lists over 2000 places. I looked at the tallest and at the height map, not at each one.

## Unsure

- Whether the two tunnels are open in the game or shut off by something the data does not show.
- Whether the east clearing can be reached in the game. If not, its lines should be paler (F-03).
- Whether the dark rings are shallow pools.
