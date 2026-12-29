# Review r0 of map 2/1, after the feedback on the river

All 40 cells looked at. The remarks river-course, east-bank-strips and river-course-water are followed. One new finding, low: a tiny loop in the shore at I-9/b4.

## Unsure of

- **The river lies off the data.** Outside the landings its course is the game map's, as river-course asks, so it does not fit the texture and height maps. Not raised.
- **Islands and far banks** are bare paper with full shore lines, read as coast (S-04). If the editors see them as parts nobody can reach (S-02, F-03), their lines should have half the opacity. The data does not prove that they are out of reach.
- **Newtpool's leader** goes against the letter of N-08, as in the last run. Its dot now lies nearer the islets, in open water.
- **South Landing** stands south of its landing, not east of the river as on the game map. A leader from there would cross the river and its banks.
- **Closed tunnel ends** at (784,1044) and (724,1140): the game map leaves them open, no exit is in the data.

## Tool warnings

- lint: six of the seven loose ends are the river's three open ends, which fade out; the seventh is ledge-1, which ends where the slope can be walked.
- reach: the ways it lists are meant. The South Landing is reached by barge only, and the ways to 2/2 are cliff slopes, a bare bank and the river.
- doors: _02s and _02t belong to the barges at the piers, no wall needs an opening.
- drops: the tallest are at the piers and barges; the rest are short pieces along shores, rock and tunnels. None looked like a missing ledge.
- leaders: "ends on no drawn floor" for Newtpool is right, it ends on the water it names.
