# Report: Buburimu Peninsula, map 118/0, rounds r0 and r1

There were no remarks. Round r1 answers three findings.

## Round r1

- F003: the walls on the way to the southwest overlook are moved apart, so the way reads as open.
- F004 and F005: every short bank line now stands where the walkable floor is broken for 7 px or more, and nowhere else. Five short lines are new. The bank near (1073, 960) follows the same rule, though no finding named it.

## What is drawn

- The plateau with its cliffs, the three beaches with the ledge above them, and the open slopes down to the large southern beach and to the eastern beach.
- The seven rocks inside the land that are large enough to walk round, the lighthouse's foot among them.
- The roads to Tahrongi Canyon and to Mhaura, with the part past each exit as context.
- Covered ways to Bibiki Bay, to the Labyrinth of Onzozo, to the Maze of Shakrami, and between the two southern beaches.
- The coast strips and islets nobody reaches, because the game map draws them.

Most walls follow the edge of the walkable floor or the edge of the coast in the height map, simplified; those along a traced line keep its id.

## Moved or left out on purpose

- The narrowest roads are widened by 2 to 5 px a side, so that their two walls do not run together.
- The coast round Mhaura south of y 1390 is taken from the game map: the data ends there.
- The northern coast strip ends at y 524, as on the game map. The data goes on.
- Two low spots in the inlets beside Mhaura, near (1118, 1312) and (1249, 1312), have no floor: nobody reaches them and the game map shows none.
- Boulders under about 100 square px are plain floor. The drops the check still lists beside walked floor are mostly these.
- The outer edge of the sea bed has no line. The sea side of the beaches has none either, as on the game map.

## Unsure

- The short lines inside the plateau and the western hollow. They are right by the data, but so short and far apart that they look like stray marks, and the game map draws nothing there. The check calls their ends loose.
- The covered ways lie under ground people walk on. They are drawn on top so that they can be seen.
- The exit to the Labyrinth of Onzozo has a context piece that the plateau hides, so the way seems to stop at (1383, 780).
- The style guide says both that the shore is outlined and that open sea has no edge. I drew the shore as the edge of the floor, with no line.

## Checks

All five exits can be reached. The islands `reach` lists are the unreached shores, the islets and small pieces of context or headland.
