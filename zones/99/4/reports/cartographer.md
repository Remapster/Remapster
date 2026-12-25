# Report: 99/4 Castle Oztroja [S], round r0

There was no feedback and there were no findings. `drawing.svg` is unchanged from the original's.

## Differences in the brief

| # | what I did |
|---|---|
| 1, H-6 | Kept the arena and its corridors. The new objects (lamp, banners, fire stands) change no floor or wall. |
| 2 to 5, side rooms | Nothing. They are lamps hanging from the ceilings. |

## To decide: the arena at H-6

The brief calls this ground gone. It is missing from this map's data, but it stands in the zone:

- The view of the whole zone shows the arena where the drawing has it, with its bridges and both corridors.
- The views of maps 1, 2, 3, 5 and 6 do not show it.
- Its north corridor meets the end of a corridor of map 2 at about (992, 577).

So I think the cut left it out by mistake. I kept it, because taking out approved work on wrong data is the worse error. If the cut is put right, the brief should also list a passage to 99/2, and the surveyor needs the second trim again. If the arena is to go, `arena-kept` in the handoff names the groups to remove.

## Checked

- Halls, side rooms, trap room and entrance corridor fit the walkable floor. The passage to 99/3 is open.
- The line across the north corridor at y 588 stands on a real drop, seen in the zone view.
- `svgq finish` found no missing drops. Its loose ends and islands are all in the arena's part, in lines and floor taken over from the original. It finds no wall line at the doors _kr2 to _kr5: they are small objects in the middle of the side rooms.

## Unsure of

- Whether the arena belongs on this map: that depends on the cut.
- Whether players can get into the arena in this zone. I saw its geometry, not how the trap door works.
- The arena was compared with the zone by eye. This map's data has no floor or traced lines there to measure against.
