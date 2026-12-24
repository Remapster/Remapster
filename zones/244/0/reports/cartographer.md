# Upper Jeuno 244/0, cartographer, r0

First round: no feedback and no open findings.

## Drawn
- The street from the Batallia gate to the plaza, with the two courts, the east alley, the sunken stables yard and the temple terrace. All four exits are open and can be reached.
- Past the exits: the Batallia road and the two curved ways, about as far as the game map draws them. Nothing past the Residential Area.
- The gatehouse and the piers of the arches as closed blocks, as on the game map.

## On purpose
- Nine of the ten rooms are gold on the game map, so they have no outline and no door gap. `svgq doors` calls their doors shut or without a line, and `svgq reach` calls the floor under six of them an island.
- The stables room (443) lies under the street. It is dashed on `walls-hidden`, not in `interiors`, because compose drew it solid there.
- The heights of the floor colours are set (main 0, lowest -30, highest 90), so that the yard is darker than the street.
- The three landings nobody reaches are outlines at half opacity.
- Three narrow dead ends are not shown open (see the handoff). The low fences and parapets round shop 447 have no line.
- The loose ends lint lists are the ends of ledges beside stairs, the fence in the yard, and two landing outlines that end at gold buildings.

## Unsure
- Whether room 443 may stay on `walls-hidden`. The tools do not count it as a room outline.
- The two dark stubs of room 443: the northern one is drawn, the small western one is left out.
- The sunken strip beside room 444: the game map hints at it, but at this scale its two lines run together.
- The pier by room 450 at (900, 1045) and its partner by the pit at (938, 1025) carry an arch. The game map leaves both out.
