# Castle Oztroja 151/4, regeneration of 2026-12-27, round r0

The two trims of the last run stay, with one operation added.

Trims
- `upper`: entrance corridor, cross halls, four rooms, trap room (72 yalm), and the open-air arena with its bridges, ramps and north terrace.
- `lower`: corridor under the trap room (55.8), arena ground, passage under the north terrace, north corridor.

Why two: the trap room lies over the lower corridor, the terrace over the passage, and the open bridges over ground one walks on.

Changed
- `upper` now cuts the ceiling of the north corridor (box 244,143 to 252,163.6, above 63 yalm). Before, the picture and heights showed that ceiling, 64 to 70 yalm, where the floor is at 55.8 to 61.8. The cover could not tell, since that floor is in the target of `lower` only.
- Wall lines: `lower` is the same. In `upper` two lines, traced at that ceiling, are gone, and one changed by up to 10 px. `lower` has both sides of the corridor.
- `handoff.json`: the trims entry corrected, the trap floor, nests, corridor lines, kinds of ground and slopes added or made clearer.

Cover: passes, 98.45% of `upper`, 98.43% of `lower`, 98.36% of all floor, as before.

No floor: tops of six nests, two towers and the parapet; and ground data inside solid mounds (north bridge, steps, ramps, four buttresses). The six patches under "Floor no picture shows" are the nests.

The ticket's walls, exits, pits and labels are for the later roles. There was no feedback and no open finding.

Unsure
- The nests: the cover says players reach them, but the reach test was off for this map. That nobody can is judged by eye.
- The game map draws nothing north of about v 226. The arena is kept, since it is in this map's data.
- The no-floor boxes at the ramps and steps also take in a little real ground at their edges.
- Whether the two sunk channels in the arena hold water: the data says so, the pictures show them dark, and the game map does not reach there.
