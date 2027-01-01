# Review r0 of map 6/0, Bearclaw Pinnacle

All 28 cells were looked at. No new finding. F001 and F002 are fixed, and the ticket's remark is followed: ledge-1 bends north-west with the step (H-4), and ledge-2 stands on the edge of the shelf at the bend (I-11).

## Routes

- Exit to Uleguerand Range (J-11) to the cave (H-5), by J-11, I-11, I-10, I-9, I-8, I-7, I-6, H-6, H-5: open all the way, no line across. Cleared up: ledge-2 at the bend (I-11) is short and open at both ends, so it does not close the way.
- Cave (H-5) to the crevasse (G-4, F-4, E-4, D-4): the way ends at a brown pit, and the picture says why. Cleared up: the crevasse is black in the texture, and `stops.geojson` has an unseen wall about 3 yalms before its rim.
- Cave (H-5) to its north end (H-4): a dead end between the rim and the rock, clear in the picture. Cleared up: ledge-1 follows the step there, and people can walk round its ends.

## What the tools print

- `reach`: no floor at the way to 6/105. That place is far outside the map, at (6201,-3111), so nothing can be drawn there.
- `lint`: three gaps and a loose end, all at the ends of ledge-1 and ledge-2. They are open on purpose: the ground is a slope there.
- `drops`: the lines at (1436,1462) and (1488,1492) lie on the way past the exit that is left out (E-02), the two near (1320,1424) and the ones at (802,442) and (1056,1332) on shelves outside the drawn floor.
- `doors`, `labels`, `leaders`, `decor-check`: nothing.

## Unsure

- ledge-1 and wall-1 come within about 5 px of each other at y 584 (H-5). Both lie where the heights have them, and the gap still shows at zoom 2.
- The low mound in I-12/c1 has a sharp edge of about 1.1 yalms near (1172,1490), but only about 2 yalms long. I left it without a finding.
- The bottom of the crevasse is floor in the data. That nobody gets down there rests on the unseen wall and the simulated walker; nobody tried it in the game.
- The strip of cave floor between the unseen wall and the rim, with the north end of the cave, is drawn at full strength. `reachable.geojson` counts it as reached, `stops.geojson` calls it unreached.
- The brief's passage to 6/105 (Central Entrance) has no place on this map. How players get from here to the rest of the zone is not in the data, so the map does not show it. An editor may know.
- There is no game map, so landmarks and names had nothing to be compared with.
