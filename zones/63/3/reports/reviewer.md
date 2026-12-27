# Review r0 of 63/3, Lebros Cavern

No findings. All 16 cells were looked at beside the heights, the texture and the game map.

What I am unsure of:

- **The four pits** at (992, 1176), (1060, 736), (1188, 868) and (740, 1120) are plain floor. The walkable floor of the data runs over all four and the game map draws none, so this follows the style guide (W-12 is for pits nobody can walk on). Three of them show lava in the game; whether they should be landmarks is for the editors, and then on all maps of the zone alike.
- **The south end** (H-10, H-11) lies about 10 yalms above the rest, and the map does not show it: one step of tone is 15 yalms. I raised nothing, as H-01 lets a map with little height keep nearly one colour.

What the checks list, and why it is no finding:

- `doors` calls _1rf walled. Both walls run along the tunnel, about 17 px apart, and nothing crosses it.
- `drops` lists 134 places without a line. I did not look at each one. The groups I looked at are the uneven tunnel floor (1.1 to 1.2 yalms), small rocks against the walls (3.2 to 3.5 yalms high, about 5 yalms wide), the frames of the doors and the rims of the pits. The game map draws none of them.
- The 3D view at the climb in H-10 came out too close to the rock to judge. That it is a ramp rests on the texture and the height map, which show no steps.
