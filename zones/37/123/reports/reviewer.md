# Review r0, Temenos 37/123 (regeneration)

No findings. All 68 cells were looked at. There is no game map to compare with.

## Remark rim-pieces-pale

Followed, in both chambers alike (G-11, G-12, F-11, H-11 and I-11, I-12, J-11).

- Paler: the outer wall behind the upper pillars (wall-29, wall-32), the three lower pillars (wall-13 to wall-15, wall-19 to wall-21) and the shaft's edge along those pieces (wall-17, wall-23).
- Full: the two pieces beside the corridor, the two upper pillars, the bridge and the platform.
- Checked at a point in each piece: `reachable.geojson` has floor in the two pieces beside the corridor and on the platform, and none in the four behind the pillars.
- The marker map_to_a is at (1151,1455) in the brief, on the platform. The drawing has no sign for it, which is right (N-02).
- The four gates of the remark shut-gates are still closed: wall-24 (H-5), wall-25 (H-9), wall-26 (G-8), wall-27 (I-8).

## Routes

- West shaft chamber to the southwest hall: G-11, G-10 (door _11n), G-9, F-9, E-9. Clear.
- Southwest hall to the northwest hall: E-9, E-8, E-7, E-6, E-5. Clear; the slopes beside the ledges are open.
- Northwest hall to the middle hall: E-5, F-5, G-5, G-6 (north ramp), G-7. Clear.
- East shaft chamber (people arrive here) to the southeast hall: I-11, I-10, I-9, J-9, K-9. Clear.
- Southeast hall to the northeast hall: K-9, K-8, K-7, K-6, K-5. Clear.
- Northeast hall to the middle hall: K-5, J-5, I-5, I-6 (north ramp), I-7. Clear.
- West side to east side: only through the middle hall, G-7, H-7, I-7. The gates at H-5 and H-9 are shut and read as walls.
- South ramps, G-9 to G-8 and I-9 to I-8: each ends at a shut gate, and the line across reads as closed.
- Middle hall to the small rooms and the balconies: G-7, F-7, E-7 and I-7, J-7, K-7. Clear; an unseen wall follows each rim, so there is no drop and no arrow.
- The two blind corridor ends, G-4 and I-4, end at a wall. The 3D views show door leaves there, and the data has neither a door nor an exit. Cleared up by the handoff blind-doors.
- Walked again in this run on four zoom 2 pictures, as all cells count as changed: the routes above still hold. In both shaft chambers the way ends on the platform; the paler rim behind the pillars reads as out of reach.

## What the checks flagged

- lint: the four gaps at y 1297 are the jambs beside the door openings; the loose ends are the lower ends of the ramps, which are open; the stubs are the gate jambs.
- doors: _j1d is a box in the middle of the west platform, in no wall.
- drops: the four of about 1 yalm at y 1380 are the thin rails into the chambers, about 1 yalm long, too small for a line.
- reach: eight islands are the rim pieces behind the pillars, now paler; the ninth is the map itself, which has no walked exit to start from.

## Unsure

- Where the teleporter in the west shaft leads: the data names no target. If it is another zone, it needs that zone's name (N-02). The earlier question whether the shafts are lifts is settled by rim-pieces-pale, which calls them teleporter shafts.
- The halls at height 6 have the same tone as those at 0. H-01 allows it for a map with little height. An editor may want more contrast.
- The open gates and the shut door leaves were not looked at again in 3D in this run; that rests on the last run. The four shut gates are at the px the remark gives.
