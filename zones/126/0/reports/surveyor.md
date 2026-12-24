# Surveyor's report, 126/0 Qufim Island, r0

One trim, `island`. The map has one level of floor and no floor lies over other floor.

- **cut, 3 yalms over the floor**: removes the rock over the two caves (roof and floor are one object, so it cannot be dropped), the tower's entrance hall and the great wall, and the high rock between the snow fields.
- **keep Delkfutt's Tower, the pale conduits and the easternmost sea stack**: the game map draws the tower, the stack and several of the conduits.

The cover passes: 99.83% of the floor shows. Most of the rest lies at the foot of the tower.

I also tried cuts only over the caves and the wall. That passes too (99.4%) and keeps the high rock, but the snow fields and the narrow ways then merge with the rock tops in the picture. It gave about 600 px less wall line.

The tracing settings stay at their defaults. `waist_yalm=0.6` and `reach_yalm=4` each added 45 px of line, too little to change them for.

## Remarks and findings

None this round.

## Unsure

- The great wall is a landmark of the game map, but it stands over walked floor, so it is removed. It must be drawn from the game map.
- The game map leaves out the west cave. It is walked floor and leads to Behemoth's Dominion, so the trim shows it.
- The west cave has two dead ends in the data, at (189,147) and at the tower's foot (172,188). I did not find out whether either leads on; the brief lists no exit there.
- Small strips of cave floor behind the conduits show, though nobody reaches them.
