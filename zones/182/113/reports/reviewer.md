# Review r1, map 182/113 (Walk of Echoes)

The one finding of r0, F001, is fixed: the eight trees are broadleaf now. Nothing new. Walls, floor, ramps, stairs and fountain are as they were in r0, where they held against the texture, the heights and the walkable floor.

## Routes

The map has no exit in its rim and no named place. I started at Veridical Conflux 12.

- Conflux (626,1284) to the end of the south-west stairs: E-10, E-11. Steps and a jagged closed end say that it breaks off. Nothing raised.
- Conflux to the low terrace and its bay: E-10, E-9, F-9, F-10, G-10. Open all the way. Raised in r0: the kind of the trees (F001). Walked again in r1: fixed, and the new crowns close no way.
- Low terrace up the ramp to the fountain: F-9, G-9, H-8, H-9. The ramp is open and has no steps, as in the texture. Nothing raised.
- Fountain to the north stairs (G-8, G-7) and to the south stairs (I-9, I-10): both open, both closed at their broken ends. Nothing raised.
- Fountain up the ramp to the high terrace, its two bays and the broken east edge: I-8, J-7, J-8, K-7, K-8. Open. Raised in r0: the kind of the trees (F001). Walked again in r1: fixed, and the new crowns close no way.
- High terrace to its north stairs: I-7, I-6. Closed at the broken end. Nothing raised.

There is no game map to compare with.

## Checked and left

- `finish` lists 9 drops beside walked floor. Five are at the feet of the spikes on or behind the rim, four are the slanting beams of the fountain. None needs a line.
- `decor-check` names fountain-rim on wall-1. The rim starts at the water's edge and the line shows whole.
- The drops in `stops.geojson` lead only to sheets of floor with nothing drawn on them in the game, so no arrow is missing.
- `reach` calls the arena an island. That is meant: a single arena with no exit has a closed rim (T-06).

## Unsure

- The three terraces (-12, -6 and 0 yalms) have the same tone, so the map does not show which is higher. `mg tone` gives one step for 15 yalms, and H-01 says a map with little height hardly changes colour, so I raised nothing. An editor may want it otherwise.
- Two shrubs stand for many more in the game. I took that as a fair choice.
