# Surveyor's report, map 177/7, Ve'Lugannon Palace, r2

**The cover does not pass, and I found no honest trim that makes it pass.** The trim `palace` shows 68.1% of its target and 67.7% of the whole floor; the gate asks 98%.

## Why it fails

The four corner chambers are 1341.6 m.u.² of floor, 31% of the target. The walkable data has their floor at -16 yalms and the game map draws them. The game's data has no visible mesh for it: under the ceiling at -7 there is nothing, in this map's geometry or in the whole zone's (`extract meshes --of zone`, `mg view`). The cover leaves out floor with nothing over it even untrimmed ("bare"). Here a ceiling hangs over it, so it counts as "empty" once the ceiling is cut.

`notfloor`, `scenery` or an `exclude` would take these chambers out of the count. I did not use them: people walk there, so it is floor. Leaving the ceiling on would show a ceiling, not floor.

For the coordinator to decide: count such floor as bare, or accept this cover for the map. Outside the chambers about 98.9% of the target and 98.4% of the whole floor show (my own sums from the cover's figures).

## The trim

One trim, `palace`: the ring of corridors, eight cells, the middle chamber and the ramp. No walkable floor lies over other floor.

1. `cut` above 3: ceilings.
2. `cut` at -14 over the flat part, whose floor is all at -16: gate tops, mouldings and ribs that lean over the floor's edge.
3. `notfloor`, -13.9 to -5 over the flat part: the tops of those gates, mouldings and shelves (461.8 m.u.²), which the walkable data counts as floor.

4. `cut` above 2 on the ramp, since r2: its uneven walls lean over the edges of the steps.

What still hides floor is the foot of the ramp's walls, 0.45% of the target.

## Remarks and findings

None in this round.

## Unsure

- Why the chamber floor has no mesh: a see-through floor in the game, or a mesh mapgen does not read. I could not tell from here.
- `notfloor` covers the whole flat part by height. I checked it on the cover picture and at sample points, not shelf by shelf.
- The wall lines in the chambers are mostly missing or follow the gate platforms. See `chamber-outline` in the handoff.
- That the outer gates are closed is read from the data (no floor behind them, no exit listed), not from the game.

## Round r1

Sent back because the cover failed (0.677 and 0.673, goal 0.98). No input changed, and `trim.json` is the same as in r0.

I looked again for a chamber floor. At six points in the four chambers, two of them away from the middle, the whole zone's geometry holds nothing between the ceiling at -7 and the void. By name, the meshes of the chambers from -15 down are only the wall and platform mesh (`be_room01`) and the pillars (`be_room_waku01`). So no operation can show this floor. Another round with the same inputs ends the same way: it needs a change in how the cover counts floor without a mesh under a ceiling, or an accepted exception for this map.

## Round r2

Sent back for the same failure, with no input changed. The chambers stay as they are: nothing to show there, see r1.

I added operation 4, on the ramp. It brings the trim from 67.75% to 68.08% and the whole floor from 67.35% to 67.68%. It matters if the chambers are left out of the count: without it the whole floor outside them stood at about 97.9%, just under the goal; now at about 98.4%. Both are my own sums.

The run still needs the decision named under "Why it fails". A further round with the same inputs cannot pass.
