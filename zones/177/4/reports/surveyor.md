# Surveyor's report, 177/4, round r0

## The trim
One trim, `palace`: the map has one storey. The pieces of level 1 are gate tops, door frames, pipes and wall ledges.

- `cut` 1 yalm over the floor: ceilings, and the wall bulges that hid the edges of corridors and ramp. At 3 yalms, 4.6% of the floor stayed hidden; at 1 yalm, with the ledges out of the count, 0.1%.
- `notfloor`, one box west of the ramp: everything from -13.6 to -5, over flat floor at -16. It takes out 313 square map units, more than the level 1 pieces alone: ledges and slopes on the walls that the data joins to level 0 go too.
- `notfloor`, 14 small boxes: ledges on the walls beside the ramp.

## The cover does not pass: 91.97% of the target, 91.64% of all floor, 98% needed
What is missing is the middle of the oval room (handoff `oval-room-floor`), about 337 square map units, 7.9%. The game's model has no floor surface there, only a ceiling at -7. `extract bare` does not count it, because that ceiling lies over it. No cut, drop or keep can show it.

I did not mark it `notfloor`: the data says players walk there and the game map draws it as floor. The coordinator or an editor must decide: accept this cover, or let the cover count such floor as bare.

## Remarks and findings
None this round.

## Unsure of
- Whether players see a floor in the oval room, such as one the game adds separately, or an open pit with invisible floor over it.
- The ledges were judged by height, mesh and position, not each looked at in 3D.
- The wall lines of the oval room and the ramp are patchy. I tried `waist_yalm` 0.6 and the city-wall-tracer alone: by their figures neither was better, so the defaults stay.

## Round r1
The cover failed again on the same trim, for the same reason. `out/trim.json` is unchanged.

Tried on scratch copies, neither passes:
- `exclude` the middle of the oval room from the target: the trim then shows 99.8% of its target, so the rest of the map is done. All floor stays at 88.5%, since `exclude` does not take floor out of that count.
- `keep` the room's ceiling: 88.5% of the target. It hides the floor instead.

A `notfloor` box over the middle of the room is the one operation left that takes this floor out of both counts. I did not use it: the data and the game map both have floor there, and `notfloor` is only for what the style guide says is no floor. If an editor decides for it, the handoff `oval-room-floor` must stay, so that the room is still drawn whole.

## Round r2
Same failure, no new feedback or finding. `out/trim.json` is unchanged: the choice described under r1 is still open, and it is the coordinator's or an editor's.
