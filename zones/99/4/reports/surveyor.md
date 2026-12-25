# Survey of 99/4, Castle Oztroja [S], round r0

## To decide first: the arena

The brief says the ground at H-6 is gone. The zone still has it: the arena, the way to it and the shaft under the trap door. Only this map's data lacks them, and at the two points I checked, (248, 184) and (248, 205), none of the maps 1, 2, 3, 5 and 6 has them either. I think the cut left them out, but cannot tell whether that was meant. No trim can bring them back. If the cut is changed, this survey has to be done again for that part.

## The trims

One trim, `upper`, shows all the floor in this map's data: the entrance corridor, the cross halls, their four rooms and the trap room.

- `cut` 3 yalm over the floor: ceilings and upper walls.
- `notfloor` from 74.5 to 90 yalm: ledges in the walls, tops of hangings and lamps, outer tops of the halls. It takes 57 square map units out of the count. The highest real floor is at 74.1.

Changed from the original's trims:

- `lower` is gone, as this map's data has no floor for it.
- The operations by object id are gone. The ids mean other objects in this zone: six of them marked 34.8 square map units of the hall floor as no floor.
- The target now ends at 74.5 yalm. Before, it counted the outer tops of the rooms, which raised the cut and left wall pieces standing.

## Cover

Passed: 99.55 % of the target and of the whole floor. The rest is thin strips under the foot of walls. No patch is listed under "Floor no picture shows".

## Wall lines

The preview has 44 lines. They have gaps along the cross halls and at the turn of the entrance corridor, and one false line across the passage to 99/3. I tried cuts at 2 and 4 yalm and a shorter shortest line; none closed the gaps, so the defaults stay. The handoff tells the cartographer (wall-line-gaps, passage-false-line).

## Remarks and findings

None were given.

## Unsure

- Whether the arena belongs on this map (above).
- Whether players in this zone can open the trap door or the door `_2r7`. The data does not say.
