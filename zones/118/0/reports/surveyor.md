# Survey of Buburimu Peninsula, 118/0, round r0

No feedback and no open findings. The cover passes: 99.7% of `land`, 100% of `sea-caves`, 99.9% of all reached floor.

## Trims

- **land**: the whole open land. Two operations: the rock roof over the cave way to the Maze of Shakrami is cut away (nobody reaches the mountain above it), and palms, trees and bushes are dropped, as their leaves hid ground. Untrimmed, the map passed with 98.3%, but the whole Shakrami way was hidden.
- **sea-caves**: three low ways under the headlands: to Bibiki Bay, to the Labyrinth of Onzozo, and one between the two southern bays. Walkable ground lies over them, so they need their own trim. One flat cut at -15 yalm, between their floor and their roof.

Settings for the wall lines are the defaults. I tried `waist_yalm` 0.6 and 2 and `shortest_line_yalm` 12 on `land` and compared the counts they print, not the pictures: 0.6 gave more loose ends, 12 lost 1350 px of 9046. 2 gave 629 px more line and fewer loose ends, but by the role guide it drops lines along low banks, so I left it.

## Unsure

- The Shakrami cut leaves a hole with straight edges in the mountains. It does not touch reached floor, but lines there need care.
- The wall lines of `land` have gaps along some cliffs; the cartographer has to close them.
- About 0.3% of `land` stays hidden: the three sea ways, which `sea-caves` shows, and floor under a few large leaning rocks, which I left standing.
