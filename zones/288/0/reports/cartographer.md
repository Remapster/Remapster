# Escha - Zi'Tah (288/0), round r0

One remark, no findings. This run changes the hollows with water; the rest of the drawing is as it was.

## Remarks

- **hollows-with-water**: done. `data-pit` is off wall-32 to wall-39, so compose no longer fills them brown. The lines have not moved, there is no floor inside them, and the root across each pair is still floor. The handoff asks the decorator for `rm-f-pond` and takes back the older notes about dry pits.

## Added beyond the remark

- Three small ponds: wall-40 at (715, 974) in F-8, wall-41 at (881, 1163) in G-9, wall-42 at (1006, 1355) in H-11. The remark does not name them, but the brief lists them as hollows with deep water, and my floor ran over them. Each is now a closed line with no floor inside (W-12). To undo one, remove its line and its hole in floor-1.

## How it is drawn

- **Floor**: one piece of natural ground, made from the walkable data by `scratch/build.py`: smoothed, thin spikes cut, whole px. The same script writes the wall lines, so floor and wall share their points.
- **Walls**: new lines, not copies of the traced ones. The traced lines are short and broken, and many are roots. I compared the new edge with the height map over the whole map: it stands where the bank rises steeply from about 2.5 to 6 yalm. The gentler slope inside it is walkable and has no line.
- **Ponds**: four, each in two halves with the root across it as a bridge, and three small ones in the narrow ways. The narrow halves of the four are a few px wider than in the data, so that the fill shows.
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
- `drops` lists 894 places with no line. I did not go through them again in this run; in the last one I looked at the tallest and at the height map.

## Unsure

- Whether people walk round the three small ponds or wade through them. They fill most of a narrow way; the drawing leaves a strip about 2 to 4 px wide beside each.
- Whether the two tunnels are open in the game or shut off by something the data does not show.
- Whether the east clearing can be reached in the game. If not, its lines should be paler (F-03).
- Whether the dark rings are shallow pools.
