# Hall of Transference, 14/3: surveyor, r0

One trim, `hall`, shows the whole map: corridor, stage, stairs and hall. The cover passes: 98.6 % of the floor visible. There is no game map, no feedback and no finding.

## What is removed
- Everything more than 3 yalms over the floor: the ceiling.
- In the corridor, everything over 89.4 yalm: its walls lean in over the floor's edge.
- The closed doors at v 152 and v 252 (map units): doors are openings.

## What counts as no floor
- The ground inside the stage and under its stairs (140.8 square map units). The data says players reach it. In 3D it has walls on both sides and nothing but void to the north. Without this the cover would fail.
- The rings on top of the two machines (53.8 square map units each), about 8 yalms over the floor. The brief lists them as pieces that cross the floor.

A first, wider box for the ground under the stairs also took in real hall floor beside them. I narrowed it.

## Wall lines
The defaults do: 23 lines, nothing set. The lines across the north end and at the foot of the platform's steps are not walls; `handoff.json` says so.

## Unsure
- Whether people get up into the two recesses beside the stage (83.3 yalm, about 2 over the hall). They show in the picture either way.
- Where exactly the exit to Tahrongi Canyon is. The brief sets it by hand on the round platform; the 3D shows no way out in the wall there.
- That nobody gets under the stairs is judged from the 3D pictures; the data disagrees.
