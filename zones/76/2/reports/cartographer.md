# Report, map 76/2 (Silver Sea Remnants), round r0

There were no remarks and no findings.

## Drawn
- The whole floor and its walls on one level, from the texture and height maps: four large halls, the square rooms and the corridors between them. The ground is laid stone, so all lines are straight built walls. East is the mirror of west, as in the data.
- I drew the lines new on whole px rather than copying the traced ones, so they have new ids. By `svgq diff --traced`, 94 % of the drawn wall length lies within 3 px of a traced line and all of it within 8 px.
- Doorways have the narrow width of the data; the game map draws them as wide as the corridors.
- A ledge where the south halls drop about 4.5 yalms to their round south ends. The game map has no line there.

## Left out on purpose
- The terrace, rocks and discs outside the pillars; nobody walks there.
- Small alcoves in the room walls, column feet, low plinths and teleporter platforms.
- The columns at the hall centres, in two rooms and beside the balconies: they are in the data, but not on the game map.

## Unsure
- Whether people can get down to the round south ends, and back. If they cannot, those walls should be at half strength (F-03); if the drop is one-way, it needs the arrow (E-09).
- Whether the left-out columns stand there in play.
- The rooms and halls have no names in the brief; the names of the area groups are my own, by position.

## Checks
Lint and doors are fine (10 of 10 doors open). Reach reports the closed floor and the two round ends as islands, since the map has no exits; the handoff explains them. The drops still listed inside the rooms and halls are posts and column feet.
