# Surveyor's report, 177/3 Ve'Lugannon Palace, r2

**The cover does not pass: 86.0 % of the trim's target and 85.5 % of all floor show; 98 % is asked.** No trim can mend this.

## Why it fails
The middle of the two oval halls in the west, about 336 square map units each, is walkable in the data and drawn on the game map, but has no mesh at floor height, also not with the whole zone loaded. Only the ceiling lies over it, so the tool counts it as empty and not as bare. Hidden floor is 0.16 % of the target.
I did not mark the halls as `notfloor`: that would pass the cover, but they are real floor. Whether the map may go on is for the coordinator or the editors to decide.

## The trim
One trim, `palace`, since no way lies over another.
- `cut` 1 yalm over the floor: ceilings, vaults and leaning walls. At 3 yalm 4.6 % of the target was hidden, at 2 yalm 2.3 %, at 1.5 yalm 1.3 %, at 1 yalm 0.45 % (all before the `notfloor`).
- `notfloor` at heights -13 to -7.4, east of the ramp: tops of gate lintels and wall mouldings. The data counts them as reached; I judged them no floor. It takes 298.6 square map units out of the count. The floor of the halls and corridors, at -16, is outside its heights.
- The wall lines use the default settings. The city tracer alone gave 82 lines in place of 23, mostly scraps.

## Remarks and findings
None this round.

## Unsure
- Why the hall floor has no mesh. The game may draw it in some other way; I found nothing that shows how.
- Similar mouldings along the west ramp stay in the count, since a fixed height range there would also take the ramp's floor.

## Round r1
The cover failed again on the same two halls, and `trim.json` is unchanged on purpose. I listed the meshes over the middle of the north hall once more, with the whole zone loaded: only pillars reach down to floor height, no floor. The south hall is built from the same parts.
Of the target, 13.9 % is empty, nearly all of it these two halls. Without the empty part, 99.8 % shows. So a trim passes only by calling the halls no floor, which is false, and I did not do it.
Ways out, for the coordinator or the editors:
- let the map go on with this failure, the halls drawn from `walkable.geojson` as `handoff.json` says; or
- have mapgen count floor that has only a ceiling over it as bare, as it does floor with nothing over it; or
- an editors' remark that leaves the middle of the halls out of the cover.

## Round r2
No input changed and the same failure came back. `trim.json` is unchanged; the cause and the three ways out under r1 still hold. This needs a decision, not another trim.
