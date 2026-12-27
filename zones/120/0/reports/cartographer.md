# Sauromugue Champaign, 120/0, round r0

There were no remarks and no findings.

## What is drawn
- The field's edge follows the walkable floor, smoothed, with the three rock masses inside it.
- Terrace ledges come from the traced lines, joined where they nearly meet.
- Twenty ruined forts, six towers, ten free-standing walls and the two western ramparts are built walls.
- The coast is traced from the game map.
- Ways past the exits: both bridges, the way to Meriphataud Mountains, and two covered ways to Garlaige Citadel. The side cave in L-10 is a covered way.

## Moved or left out on purpose
- The cliff top between the two bridges, though the data counts it as floor.
- Ledges under 14 px, fallen logs, small wall stubs and the upper walks inside the forts.
- The two bridge arms nobody reaches, and the distant rock bands.
- The Garlaige tunnels are drawn 20 px longer than the data, to reach a readable length.
- Fort gates are drawn about 1 px narrower than they are, because compose thins the walls beside wider ones.

## Unsure
- The coast's position: it is read by eye, and the game map may sit off the data.
- The width of the open arches in the south rampart.
- Whether the terrace ledges are too many beside the game map, which shows none.
- The two beaches: floor here, although they lie past the zone lines.

## Checks
- `reach`: all 5 exits reachable, no island. `lint` lists many free ends: ledges, free-standing walls, fort gates and the coast end in the open on purpose.
- `drops` still lists many places without a line. The tall ones looked at are fort upper walks and wall tops; those under about 3 yalm were not each checked.
