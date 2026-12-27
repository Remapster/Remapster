# Report, cartographer, 177/8, r1

No remarks. Five findings, all fixed:
- F001: the middle chamber's sides moved in to x 1002 and x 1046.
- F002: the joints between wall paths moved from straight walls to square corners.
- F003: the eight cells are crosses now.
- F004: the way to 177/1 starts inside the ramp and fades out before the hall.
- F005: the four doorways between the halls and the north and south corridors are 12 px wide.

**Drawn.** The ramp, four halls, the corridors between them, eight cells and the middle chamber: one floor (level 0) with built walls. All eight cell doors are open at their true width. The passage to 177/1 is open.

**Moved or left out on purpose**
- The traced lines were only a guide: I drew the walls anew, straight, from them, the walkable floor and the ring in the texture map. No traced id is kept.
- Left out: the edges of the half-round landings, the ribs through the hall walls, the strokes across the ramp, the door ribs of _4xx, the shallow bays of the corridors.
- Level 1 is not drawn: its pieces are mouldings and door frames.

**Checks.** `svgq finish`: lint and reach are clean. Doors lists _4xx. Drops lists 37 beside walked floor with no line. By their positions and heights I take them for wall mouldings along the ramp and in the chamber, and for the ribs in the halls; I did not look at each in 3D.

**Unsure**
- Built or natural: the corridors and the ramp have a rough stone surface, but the plan is regular and the halls have a tiled band. I drew all of it as built.
- The necks to the two side corridors are 20 px wide, but their posts stand as close as at the four doorways of F005. F005 calls them right, so I left them. Narrowed to 12 px, all eight would match.
- I could not compare with 177/2, 177/3 and 177/7, which the findings name: this folder has only this map.
- Door _4xx is narrower than its neck; I drew the neck without jambs.
- The heights for the floor colours are not set. In the preview the ramp has no visible change of tone, though it climbs 16 yalm.
