# Report: 275/16 Outer Ra'Kaznar [U1], r1

## Findings
- F002, fixed: corridors 18 px wide, chambers full octagons 54 px across, with door jambs at the corridor mouths. In r0 I took the lines 3 yalms up for the wall faces. The walls lean in, and their feet stand on the edge of the floor.
- F001, fixed: one point in each side of the square hall.
- F003, fixed: solid sides on both ways past the passages.

## Drawn
- Four chambers, five corridors and the square hall, all on `floor-L0`, laid floor and built walls. No rooms (R-01, R-02).
- Two passages, west (275/14) and north (275/0), open though the game map draws walls there. In 3D a corridor runs on behind both.

## Left out on purpose
- The surveyor's plinth ends, the ring over the hall and the rubble.
- Two slim ornaments in the square hall at (1036, 1152) and (1068, 1152), too small for a line (W-08).

## Checks
- `svgq.py finish`: lint, reach and doors are OK. Drops lists 6: the two ornaments, and 4 edges at the hall's north and south points, where the drawn line runs 2 yalms off.

## Unsure
- The doorways are 14 px from line to line, about 11 px clear; the door is 12.3 px. How the other maps of the zone draw their jambs I cannot see from this folder.
