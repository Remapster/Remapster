# Upper Jeuno 244/0, cartographer, r1

A run for a regeneration ticket, on the finished drawing.

## Round r1
- F008, fixed: the rope barrier across the east alley is now a wall (wall-8). The ground behind it, which nobody reaches, keeps its floor, and its end wall (wall-7, split off wall-t33cf5) steps back at half opacity.
- Looked at, not changed: the strip nobody reaches round shop 447, behind low parapets. It is still plain floor with a full wall; the handoff asks the reviewer.

## Round r0
- Remark shaft-as-pit: done as written. wall-taa00b is one closed line with data-pit, and compose fills it brown. The floor round it is as it was. In 3D the shaft has a paved bottom, and the data has no walked floor there, so it is a pit and no hole.
- The ticket (N-03, the type of the name Artisan Bridge) is the decorator's. Nothing in the drawing changes for it. The handoff gives the clear width and length of the street there.
- Nothing else was changed in r0. The sections below are from the last run and still hold, but for the east alley (F008).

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
