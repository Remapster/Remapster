# Decorator's report, map 74/7, round r1 of the run of 2026-12-31, platform stencil

## Remarks
- platform-stencil: done. The five platforms are the stencil teleporter-aht-urhgan, upright, 20 by 20 px, with their middles at (960, 928), (1088, 928), (1024, 864), (982, 1034) and (1066, 1034). All 22 old shapes are out.
- no-drop-arrows: still met. No red arrow is on the map, and the ledge line at y 1052 is as it was.

## Findings
- F004: fixed. My two labels teleport.west and teleport.east are out of labels.json, which is empty again. mapgen places the name Alzadaal Undersea Ruins once for each of the two teleporters itself.

## As before
- Stairs in the middle corridor: five lines.
- Water: none in the data.
- Left out: fallen columns, the floor's grilles and the hanging parts of the machine. They are small, and the game map has none.

## Unsure
- mapgen's two names stand a little below the side chambers, about level with the top of the great hall. They lie on nothing, so I left them, but a player could take them for the hall's platforms.
- Small dark spots where the pale outlines of the south part meet the ledge (handoff pale-line-ends). They are in the walls, not in the decor.
