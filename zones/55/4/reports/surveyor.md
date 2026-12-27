# Survey of 55/4, Ilrusi Atoll (r0)

One trim, `atoll`, shows the beaches, caves and ship decks. The cover passes: 98.05 % of the target and of the whole floor (98 % is needed).

## What it does

- **Cut** at 3 yalm over the floor: cave roofs, cliffs, trees and masts.
- **Keep** the five boulders at the gates and the tiles of the two southern ridges. They are solid rock and the game map draws them.
- **Not floor**: tops of the boulders and ridges, ground meshes buried inside rock, and the closed cabins of the three ships.

## How the cover got there

With the cut alone the cover was 97.1 % of the lowest level and 92.9 % of all floor. It passes only because of 23 `notfloor` operations, which take 726 of 7285 square map units out of the count. Nearly half of that is the tops of the boulders and ridges. The boxes are rectangles, so they also take a little real floor at their rims out of the count; that floor still shows in the picture.

## Wall lines

The preview gives 83 lines with the default settings and follows the shores and caves well. A longer shortest line (12) removed only 6 lines, so nothing is changed.

## Remarks and findings

There were none.

## Unsure

- The data says players reach the tops of the boulders and ridges. I judged from the views and the game map that they do not; it was not tested in the game.
- Three rock spurs across the beach are cut away. In the 3D view the one at (263, 200) closes the way to the passage to 55/8 that the brief lists at (263, 192). I saw no gap, but only looked from two spots.
- The ship cabins are taken as closed because the data has no door for them.
