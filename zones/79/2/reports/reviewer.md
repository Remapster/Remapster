# Review r0 of map 79/2, Caedarva Mire (regeneration ticket #1998)

All 108 cells were looked at. Nothing new is raised. F016 is fixed; one low finding, F005 for compose, stays open. No role has to run again.

## The remarks

- **camp-gate**: followed. Two thin lines stand across the way at 1168,1151 from wall to wall, plain between them; walls and floor go on.
- **staging-point-name**: followed. Two lines in the sea east of the camp, left edge at x 1362, leader with a dot at 1190,1134, no arrow. Dvucca Isle, the name of the whole island, is still there.
- **periqia-name**: followed. One line, middle at 1070,965, leader to a dot at 1102,1074 at the open end of the covered way, no arrow.
- The older remarks still hold: one-way-3 stands at x 928 (g9-drop-arrow), and bushes stand where hills were (bushes-not-hills).

## Findings

- **F016** (decorator; F-8): fixed. bush-23 leaves a few px of land to the coast and is clear of the sign 5.
- **F005** (compose; O-1, O-13): open. The coasts wall-2 and wall-7 fade away with the sea.

## Routes

- z27g (3) to z27e (5): G-6, F-6, F-7, G-7, G-8. Tunnel, two one-way drops, tunnel. Clear; stops.geojson has a drop at both arrows, with no way back.
- z27a (9) to z27s (Map #7): H-8, G-8, G-9, G-10. Over the drop at one-way-3, then south between the two springs to the tunnel. Clear.
- z27a to z27q (Map #12): H-8, H-9, H-10, I-10. Tunnel, east basin, tunnel. Clear.
- z27c (5) to the west basin and G-10: G-9, F-9, G-10. Clear.
- G-10 to H-10 by the short tunnel: clear, both mouths open. By it and the tunnel from H-9 to H-8 people get back above the drop in G-9.
- H-10 to the camp: I-10, I-9. North through the narrow way and the gate to the tent. The gate reads as a gate; both leaders end on the camp's floor.
- Camp to Periqia: I-9, I-8. Through the west mouth into the covered way, which fades out at the dot of its name. Clear.
- The other islands have no way in the data and none on the map. Their coasts follow the game map.

## What I am unsure of

- **The name of the staging point is tight**: its last letter stands about 2 px from the coast wall-9 and its lower line just above the islet wall-52; the grid line y 1088 runs through its first line, and its leader crosses the lowest leaf tips of bush-62 and bush-63. The remark gives the place and says to keep it, so I raised none of this.
- **The name Periqia** has the grid line y 960 through its upper edge, also by the place the remark gives.
- **The portal's name** is written by hand. If mapgen adds one of its own, the name would stand twice (handoff portal-name).
- **5 for both z27c and z27e**: nothing in this folder shows whether both lead to map 5 of Arrapago Reef.
- **The drops in F-6 and F-7**: heights and the simulated walker agree that people get down and not back up. No test in the game is known to me.
- **The ground south of the basin in G-10** is left out (handoff south-of-g10).
- **Coasts under the lettering of the game map** (L-3, M-3, J-7, K-7) are partly a guess.

## What the checks print, and why it is no finding

- labels: they count the names of the four ways to Arrapago Reef, which the finished map replaces by signs, so nothing lies on Periqia or Aht Urhgan Whitegate. They say the staging point's name crosses wall-9 and wall-52; its box does, its letters do not. The Alzadaal names and The Arrapago Islands lie over water: the land has no room, or the name is that of the islands as a whole.
- leaders: that of the staging point, see above. Periqia's crosses only a name that is not on the finished map.
- reach: z27e, z27g and the middle basin are joined to the rest by drops only (handoff nw-island). camp-gate covers its way on purpose.
- doors: _273, _278 and _279 open into covered ways, whose sides the check takes for walls. _271 is the camp gate. _274 and _275 are lids in the ground.
- lint: coasts that run out at the frame, and ledges that end in the open.
- drops: 66 without a line. The tallest, 4.3 yalm at 841,1256, is at the spring in G-10; the other 42 or so I read are under 2 yalm. I did not look at each on the map.
