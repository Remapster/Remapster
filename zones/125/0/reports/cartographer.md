# Western Altepa Desert, map 125/0, round r0

There was no feedback and there were no findings.

## What I drew

- **Cliffs.** The traced lines are broken there, as the surveyor said. I made the outline from the height data instead and compared it with the game map: every bay and hill agrees.
- **Revelation Rock.** The slopes are floor. The sheer top is left as paper, with the larger ledges round it as short strokes.
- **Ruins.** The open trenches are laid floor with built walls. The ways under the sand are dashed covered ways. The court of the central ruin has a pit in the middle.
- **High plateau, south-west (D-11, D-12).** It is not on the game map. It holds a ruin and an exit to Quicksand Caves, and a cave leads up to it from Scorchvale.
- **Exits.** All 16 have their way drawn. The caves are shortened past the exit.
- **Outer desert.** Five fading strips past the ledges, about as deep as on the game map.

## Moved or left out on purpose

- Traced lines are not used, except the pit's. The ruin walls are drawn anew with straight lines, close to the traced ones.
- Small ledges under the cliffs, rocks and the thin lines at tile edges are left out.
- Eight of the nine listed doors are pillars or blocks, so they have no opening.

## Unsure

- **Cave mouths.** The data has a gap of about 25 px between each mouth and its cave (Kuftal Tunnel, Rabao, Korroloka Tunnel, both to Eastern Altepa Desert, and the two in Scorchvale). I joined them by eye. For Kuftal Tunnel I left out a bend to the south that would have crossed the cliff line.
- **High plateau.** Its south and west edge comes from the texture. In the pictures the ground also runs on a little at the tile edges near (434, 1430) and (550, 1517); I closed the edge there.
- **Hole in a trench wall at (1030, 1103).** It is a low, dark opening. I could not see where it leads, so the wall is closed there.
- **Blind cave at (752, 1510).** It has no exit in the data.
- **Pit in the central court.** I found no floor below it in this map's data. I did not check Quicksand Caves; if people can drop through to it, it should be a hole.

## Checks

`svgq finish` still reports problems. I read them as follows:

- Loose ends: the ledge strokes on the rock, and the fading ends of ways and strips.
- Not reachable: it counts the dashed covered ways as walls.
- Doors: the pillars and blocks above.
- Drops: the tall ones beside walked floor are where covered ways open into the trenches. I did not go through the roughly 2,400 far from walked floor one by one.
