# Report: 275/4, r0

First drawing of the map. There were no remarks and no findings.

## Drawn
- Two rings of four octagonal halls, the great hall, the west hall, and the corridors between them: all laid floor with built, straight walls. The eight ring halls and the west hall share one shape.
- Corridor walls stand at their inner face, 12 px apart, as wide as the doors. The game map draws them wider.
- The great hall follows the data, not the plain box of the game map: slanted corners, two solid pillars, and beside each pillar two drops (178 to 176 and 176 to 170 yalms).
- Six passages are open. Two of them the game map shows as closed walls: door _7mi (south, to 275/7) and door _pm6 (east, to 275/8). The 3D view shows a door and a corridor at both.

## Left out on purpose
- The floor behind the slanted walls of the great hall, and the straight traced lines at v 934 and v 1042: the edge of a hidden slope.
- Lintels, wall brackets, door jambs and the low kerb along the east wall.
- The root and the broken floor round it in the northeast hall of the south ring, and the stepped platform in the west hall. Both are in the handoff.

## Checks
- `lint`, `doors` and `reach` are fine; `reach` names the two narrow ledges, which are meant.
- `drops` still names 14 places without a line: door jambs, the broken floor round the root, and edges at the pillars and slanted walls that a drawn line already stands for.

## Unsure
- The ledge at 176 yalms is only about 9 px wide between its two lines. One line for both drops would be calmer.
- The gap round the root could be a pit (W-12). It is a few px wide and mostly filled by the root, so it stays plain floor.

## Round r1
- F002, fixed: the ways past the south door (floor-4) and the east door (floor-5) are marked as not covered, so their sides are solid like those of the other four. Nothing else changed.
