# Survey of 76/2, Silver Sea Remnants, round r0

## Trim
One trim, `halls`. The map has one walkable floor, from -8.5 to 4 yalms, and no walkable floor over other floor.

- `cut` above 3 yalms: ceilings and upper wall parts over the halls and corridors.
- `notfloor` from 4.6 yalms up: tops of wall mouldings, ceiling edges and column capitals. The highest real floor is at 4 yalms, in the ring of halls in the centre. This took 759 square map units out of the count.

## Cover
Passed: 99.6% of the target and 99.4% of all floor show. "Floor no picture shows" is empty. What stays hidden is slivers under pillars, posts and door frames.
Before the `notfloor` the target stood at 98.4%, but all floor at 93.0%, because the mouldings counted as floor.
The cover also reports 746.8 square map units of unreached floor as visible. That is 98.37% of the 759.2 taken out by `notfloor`, so I read it as the same mouldings counted again, not as a lost area.

## Remarks and findings
None this round.

## Unsure
- Each south hall has a round end 4.5 yalms lower, with no stairs that I found. The game map draws it without a line. I kept it as floor; how people get down is open.
- The scenery outside the south windows still shows in the picture and gives stray wall lines. I left it, since it hides no floor.
- Columns stand in the data at the centres of the four large halls, in two square rooms and beside the south balconies, but the 3D view shows none at the one spot I looked at, and the game map draws none. The wall lines have a small loop at each. I advise leaving them out (handoff `centre-columns`).
