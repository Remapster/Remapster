# Report, map 9/7, r0

There were no remarks and no findings to answer. For the regeneration ticket, the decor now follows the style guide of today:

- **Stairs** (F-08): added the two flights of the north-west corridor, 10 treads in the south flight and 8 in the east one, 5 px apart. The texture and the heights show real steps there.
- **Lift** (E-10): the small circle inside the ring is gone, so the platform is plain. The label is now "Elevator" instead of "Lift", in type place. It does not fit inside the hall, so it stands below it with a leader.
- **Dais**: took out the small half round for the carved relief at the wall. The game map does not show it.
- **Holes and pits**: none of the decor's. The round opening in the hall is the lift.
- **Exits**: none on this map, so no exit labels.

Unsure of:

- The leader crosses two lines, the edge of the lift and the hall's wall. I read N-11 as allowing it, as the first is the lift's own shape; `svgq.py leaders` reports it.
- The east flight goes on about 10 px farther in the data than its treads do. They stop where the corridor fades out, because compose does not fade treads.
- I could not see how the other maps of the zone place their "Elevator" label (Z-01).
