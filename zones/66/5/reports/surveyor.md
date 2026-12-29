# Surveyor's report, map 66/5 Mamool Ja Training Grounds, round r0

One trim, `grounds`, shows the whole map. The cover passes: 98.3 % of the trim's target and 98.2 % of the whole floor. No patch of floor of 20 square map units or more is missing.

## What is removed, and why

- Everything more than 3 yalms over the floor: tunnel ceilings, tree crowns, high rims.
- `rz3_rob_st1` and `rz3_rob_coo1`: a second, dry version of the nine terrace and bank tiles round the three pools. It laid grass over half of each pool and mounds over ground that counts as walkable. The version with water stays, and the pools now have the shape the game map draws.
- The tank with its jars at (264, 314.7), furniture.

## What is marked as no floor

- The top of that tank.
- The tops of the ceiling seams over nine tunnel gates, about 9 yalms over the way. The data counts them as floor, and they left black bars across the tunnels. The way under them still counts. Together with the tank 6.9 square map units of 3630.

## Remarks and findings

None in this round.

## Wall lines

Looked at over the picture, with the default settings. They follow the tunnels, pools and terraces. Trying `reach_yalm` 4 and `waist_yalm` 0.6 changed little, so nothing is set. Some outer edges of the terraces have gaps. The lines close two passages that must be open (see the handoff).

## Unsure

- Which version of the pool tiles a player sees, and whether it changes during the event. The game map and the walkable floor both fit the one with water.
- Whether the footbridges should be drawn: the game map leaves them out, but people can walk on them.
- What still counts as hidden is mostly the low ground under the footbridges and thin strips under the rim of the terraces.
