# Palborough Mines, map 143/3, regeneration run, round r0

## This round
- F009, fixed: a natural ledge line (ledge-27) crosses the south tunnel at about y 1184, where rubble makes a step. There is no smooth way up beside it. Nothing else in the drawing changed.
- The ticket (#177): the red one-way arrow at the exit from Waughroon Shrine (I-10) is the decorator's. The handoff says where the step is and that the arrow points north.

## Last run, round r2
- F007, fixed: the middle of the round cave in the north is marked as a hole, as floor of map 143/2 lies below it. No shape changed.

## Last run, round r1
- F001, fixed: the round cave past the north passage is drawn, with a way out on each side.
- F002, fixed: the cave past the east exit is whole and goes on as a narrow way, which fades.
- Nothing else moved. The first drawing was round r0.

## What I drew
- Laid halls and corridors with straight walls, tunnels and caves with natural ones; the floor changes where the paving ends.
- The canal with both banks, three bridges and the platform with its two gates.
- The round cave past the passage to 143/2 and the caves past both exits to Waughroon Shrine.

## Moved or left out on purpose
- The two big halls have straight walls: ledges, cut corners and small pillars are left out, up to about 3 px.
- Arch pillars along the corridors, rubble, timber and crates are left out.
- Bank lines are moved by 1 or 2 px where the bank would close up between two lines.
- The tubs and the engine at the platform, and the counterweight well beside the lift, are not drawn.

## Unsure
- The step in the south tunnel is lowest by the west wall, about 0.8 yalm, which is under the 1 yalm people can walk up. It has a sharp edge there and the data says people only arrive here, so the line runs on to the wall. Not tried in the game.
- The round cave in the north belongs to 143/2. Hold it against that map's drawing when there is one.
- The side ways of that cave are about 20 px longer than on the game map, or compose would hardly show them.
- The cave past the south exit still fades half way, as the game map goes dark there.
- West rockfall (865, 951): closed as on the game map, the tunnel behind it paler. Not proven that players cannot pass.
- East rockfall (1248, 953): open as on the game map, though it looks blocked in 3D.
- The canal runs to the edge of the data, longer than on the game map. I do not know how far players can walk there.
- Whether players can climb from the banks to the bridges everywhere: the slopes beside them are about 1.2 yalm in places and have no line of their own.

## Checks
`svgq.py finish` calls the exit z3z4 not reachable, as ledge-27 shuts it from the north: that is meant. It still names: two loose ends (the cut tunnel mouth at (1503, 1024)), the island behind the west rockfall, three small door boxes at the tubs, and drops. In r0 of the last run I read the tallest 40 of the drops: they are the walls of the south exit cave, which compose draws, the left-out hall ledges, rubble, bank slopes and the edges of the tubs and engine.
