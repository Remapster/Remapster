# Rolanberry Fields (110/0), cartographer, round r0

There were no findings and no feedback to answer.

## What I did
- **Outer edge**: follows the foot of the cliffs, taken from the slope of the height map and simplified. The traced lines had two or three lines side by side there; only the inner one is kept. Where a piece follows a traced line it has that line's id.
- **Four rock massifs** inside the fields are closed walls with no floor inside.
- **Ledges**: 19 lines along the rocky banks across the fields, most of them 5 to 8 yalms high. They match the lines on the game map. The gaps between them are ramps.
- **Three stone walls** in the valleys to the bridges, open at their arches and at the gate.
- **Bridges**: the two outer ones are ways past an exit. Market Bridge is floor as far as its round platform, and its two arms fade out.
- **Crawlers' Nest**: two covered ways with dashed sides.
- **Coast**: drawn from the game map, as the data has no sea.

## Left out on purpose
- The free-standing ruined walls, the low walls along the road, fences, the white shells and two huts.
- Lines for slopes that fall to the south: each would be only about 30 px long.
- floor-L1: the surveyor says nobody walks there.

## Checks
- `reach`: all 6 exits can be reached.
- `lint` names 30 loose ends: ledge ends in the open, the sides of the wall openings and the two outer ends of the coast. All are meant.
- `drops` still lists thousands. I looked at the longer ones inside the drawn floor: they are ruined walls, low field walls, shells and the two huts. The tall ones I looked at lie in and behind the cliffs. I did not go through the whole list one by one.

## Unsure
- Market Bridge: the data's three arms, or the one straight line of the game map?
- Great Jeuno Bridge: about 150 px past the end of the data are added, to match its length on the game map.
- The ruined walls near the bridges are large, up to about 30 yalms long. An editor may want them drawn.
