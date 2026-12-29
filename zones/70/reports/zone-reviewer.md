# Zone review r0, zone 70 (Chocobo Circuit)

All seven maps were looked at whole beside the game map, the stable maps and the passages also closer and in part in 3D.

**Findings:** six. 70/3 and 70/4 draw the counter of the stable hall as a wall (medium, one finding each for the cartographer and the decorator). The way out of 70/3 and the five passages of 70/7 are dashed, their counterparts solid (low).

## Unsure

- **Dashed or solid.** The corridors have a ceiling of their own. I read E-02 so that this does not count as covered, as 70/1 does. If the editors see it the other way, 70/1 has to change and not 70/7.
- **Which passage meets which.** `passages.json` has none between 70/1 and 70/7. Five ways on each side and the stairs going up say they belong together; the game's data here does not prove it.
- **The two ways south out of the race halls on 70/1** (854,1325 and 1194,1325) have no counterpart on any map. They may lead to the track by a warp. Nothing raised.
- **The one passage in `passages.json`** joins 70/7 to floor in the west that has no map. I took it as floor the game gives no map (F-05).
- **70/7, the north-west and south-west ends:** the game map leaves its lines open there, the finished map closes them. No other map or exit lies there, so nothing raised.

## Seen, not raised

- Two-line exit names are centred on 70/4 and 70/6, and set to the left on 70/2 and 70/3, as the game map has all four.
- Only the exit label of 70/2 has a `link` (230). Links to other maps are not built yet.
- The round platforms in the stables and the hub are drawn on no map, nor on the game map.
