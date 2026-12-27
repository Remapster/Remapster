# Report, map 29/2, round r2

There were no remarks. F001 to F005 were fixed in r1, F008 and F009 in this round; `replies.json` says how.

- **Islands**: all 16 are drawn as plain natural floor inside one closed rim. The rim is the edge of the connected turf within the walkable floor, smoothed, and checked against the texture map and the game map.
- **Stone platform**: the paved spot at the geomagnetic fount is laid floor with a straight edge and no ledge.
- **Notches**: the cracks round loose rocks at the rims are cut out of the floor, as on the game map, although walkable.geojson covers them.
- **Central land**: coast, hill feet, two mesas, the central hole and the north-east bay with their rocks, from the height map. Nobody reaches it and the data has no floor there, so it has pale lines and no floor.
- **From the game map alone**: the south-west coast below y 1248, the hill line beside it down to 962,1335, one open line round 1050,1300 and the arch from 1350,1316 to 1393,1333. The geometry of this map ends there.
- **Left out**: the bay in the land at 1262,1196 to 1331,1248 (F009), floating rocks, the wooded block in the west, the island at 121,348, and the second line the game map draws along the hills.

## Unsure

- Whether the central land should have the floor colour, as its low ground has on the game map.
- Whether the flat invisible sheets are floor. I followed the surveyor and ended the floor at the rim.
- Whether the loose rocks in the notches can be stood on; they are left out of the floor.
- What the two zone markers in the open air mean; the brief lists no exits.
