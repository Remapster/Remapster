# Report, map 72/12, round r0

## Remark
- ticket-2026-12-31, followed: the outer walls of the two low terraces are pale (`data-unreached="1"`).
  - North-west: wall-t9fa99.2, wall-td132f.2 and the curve wall-101.
  - South-east: wall-t9222a.2, wall-te9fc1.2 and the curve wall-201.
- Four traced lines ran round the hall and the terrace in one piece. Each is cut in two where it meets the ledge; the part round the hall ends in `.1` and keeps its full line. No point moved.
- The ledges, the walls of the halls, the floor and everything else are as they were. No arrow is asked for.

## Unsure
- The two columns on each terrace keep full lines, because the remark names the outer walls only. F-03 by itself would make each wall of such a part pale. I cannot see from here how the other maps of the zone have them; they should be alike (Z-01).
- Where a pale wall starts at the ledge, compose lets the full line stick out about 2 px. It shows only when enlarged.

## Checks
- Preview looked at: both halls, and the whole map.
- `svgq lint`: nothing found. `svgq reach`: only the four places the handoff says are meant.
- `svgq doors`: no line across any door, as before. `svgq drops`: 12 edges of 1 yalm without a line, all round the two square platforms at (938, 874) and (1174, 1108), which are the decorator's; 5 more are high on the walls with a drawn line just off.
