# Report, map 2/2, Carpenters' Landing, r1

## Findings
- F001, fixed: `wall-tbeb37`, `wall-tdd7a0` and `wall-t0e072` now have `data-unreached`, so the west and east banks have light lines, as on 2/1. The walkable data of this map agrees: the west bank joins neither the landing nor anything else here.
- F002 is the decorator's, but it also asks for the east shore to go on past the passage. That shore is a wall, so `wall-4` now runs on to y 1220.

## Drawn (from r0)
- The San d'Oria valley, with the gatehouse and its passage as the exit.
- The rock tunnel to the landing, as a covered way. The game map leaves it out.
- The North Landing with its dock, and the shelf to the small headland.
- The west and east banks, which nobody can reach. The game map leaves both blank.
- Both shores of the river, one line each. The ledges on the northern arm have no floor.

## Moved or left out on purpose
- Broken traced lines were joined and simplified. Lines on cliff tops, at the straight ends of the terrain, and round trunks, rocks and bushes were left out.
- The drops still listed by the check are, as far as looked at, trunks, plants, rocks, cliff slopes and the cut edge of the gate passage.
- The dock and the shelf are 1 to 2 px wider than in the data, so that their floor shows.
- The door _02u has no opening: it belongs to the ferry.

## Unsure
- This map has no measured data past y 1184. The west bank's shore there follows the game map; its cliff side and the end of the east shore are by eye from a 3D view.
- The last 16 px of the north-west shore follow the game map, as the data stops there.
