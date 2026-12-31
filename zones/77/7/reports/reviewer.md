# Review r0, map 77/7 (Nyzul Isle)

No findings. All 81 cells were looked at.

## Routes

The map has no exit, passage or named place, so the walk starts on the pool chamber D-6 and goes through every chamber and corridor.

- D-6 to F-4, by E-6, F-6, F-5: open and clear; nothing raised.
- F-4 to J-4, by G-4, H-4, I-4: the stairs read as stairs; heights rise evenly from 0 to 4 yalm; nothing raised.
- J-4 to L-8, by J-5, J-6, K-6, L-6, L-7: open, also at the door _k5u; nothing raised.
- L-8 to H-8, by K-8, J-8, I-8: stairs up from 4 to 8 yalm; nothing raised.
- L-8 to J-12, by L-9, L-10, K-10, J-10, J-11: open, also at the door _k5t; nothing raised.
- J-12 to F-12, by I-12, H-12, G-12: stairs as at H-4; nothing raised.
- F-12 to D-10, by F-11, F-10, E-10: open and clear; nothing raised.
- West recesses of D-6, D-10 and H-8: a player may wonder why they end. The 3D view at D-6 shows a closed double door, and the data has no exit there, so the wall line is right (E-01). D-10 and H-8 were judged by the texture, the heights and, for H-8, a view from across the chamber.

## Unsure

- The `drops` check did not run: measure.py stops with a geometry error (TopologyException near px 1398, 1240), with `--trim all` and with `--trim chambers`. In its place I looked at the height pictures of most blocks and measured seven lines across corridors, stairs and the pool platform. I saw no drop that needs a ledge. `stops.geojson` is empty.
- Whether the three west doors ever open in the game cannot be told from the data. If they do, they need openings.
- Three posts stand at the rim of the pillar base in F-4, F-12, J-4 and J-12. They are tall, but only about 4 by 9 px seen from above (measured in F-4). I accept that they are left out.
- The pools have no water surface in the data. They are drawn as ponds because they look like water in the texture and the 3D view.
- Of the fifteen blind stubs behind the chamber walls I looked at one in 3D (D-7); it is a solid wall. The others have the same shape in the data.
- There is no game map, so landmarks were compared with the texture and the 3D views only.
