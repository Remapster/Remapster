# Lebros Cavern (63/1), surveyor, r0

One trim, `cave`. The cover passes: 98.05% of the floor shows (98% is needed).

## The trim and why
- Everything over 3 yalm above the floor is cut: rock ceilings and the high gorge walls. No walkable way lies over another, so one trim shows all.
- The lava surface (`mag_camid`) is marked as not floor. The data counted it as floor, more than all the real floor together. Four lava squares wholly outside the gorges are dropped.
- Shelves of rock in the gorge walls that nobody reaches are marked as not floor. Without this they hid the ledges people use.

## What was tried and not kept
- Dropping all the lava gives cleaner wall lines. It also leaves floor over the pools with nothing drawn on it, and the cover fell to 97.2%. The lava stays, and handoff `lava-square-lines` lists the false lines to cut.

## Remarks and findings
None in this round.

## Unsure of
- Whether players can walk on the lava pools. The data has level ground over them; the game was not checked. They count as floor here.
- That the high shelves cannot be reached is judged from their heights and the 3D pictures.
- The margin is small. Most of what stays hidden is that ground over the big pools running on under the rock round them.
- The rim of the gorges has few wall lines. The cartographer has to draw it from the picture.
