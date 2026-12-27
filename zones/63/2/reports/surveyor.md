# Surveyor report, 63/2 Lebros Cavern, r0

One trim, `cavern`. All the floor people walk on is one storey, so one picture shows it all.

- `cut` 3 yalm over the floor: takes the rock roofs off the tunnels, the chambers and the lava hall.
- `notfloor` on the lava surface (`mag_camid`): the data counts it as walkable, but it is a liquid 2 to 13 yalm below the ways that runs on under the rock. It stays in the picture.

Cover: 98.7%, passed. All the patches under "Floor no picture shows" are this lava. The tunnels and chambers match the game map.

Tried and dropped: marking the four rock columns in the hall as no floor (they broke up more), and keeping them whole (cover 97.8%, fails).

Remarks and findings: none this round.

## Unsure

- The style guide does not name lava in its list of what is no floor. I read it as a liquid, like water. The data says players reach it. If the editors see it as floor, the `notfloor` goes.
- The lava hall's outer walls and the columns have only partial wall lines; the cartographer has to draw them from the texture.
- The pits in the chambers are not on the game map. I left them visible.
