# Windurst Waters [S], map 94/1: the cartographer, r0 of the regeneration run

## This round

- east-gate-closed-from-west, done: wall-107, a built wall line at x 1408 from y 1117 to 1127, closes the opening of the gate over the road east (K-9). The walls beside the road and the road's floor east of the gate are unchanged. The two gate walls it joins are the decorator's (east-gate-posts), so the preview shows the line alone in the road.
- east-gate-from-east-open-question: nothing changed for it. No arrow is asked for, and the handoff says so.
- Nothing else in the drawing changed. The handoff entry east-road is rewritten to match.

## What is drawn

- The town on the west lake, its decks and jetties, the paths between the lakes, the crossroads, the Aurastery with its narrow walk round the moat, the Acolyte Hostel, the glade before the Residential Area, and the shores of both lakes and the Blacktea River.
- What the game map stresses is kept; shapes and places are those of the data. The two differ in places: the court, the plaza and the river's southern run.
- Floor is laid in the town, on decks and bridges and in the Aurastery and the hostel; the roads between the hills are natural ground. Walls beside rock and grass are natural, the others built.

## Moved or left out on purpose

- The land behind the shores and beside the roads stays bare paper, as on the game map, though the data counts it as floor.
- Buildings the game map fills with gold have no outline, no rooms and no upper floor (R-06).
- A stone wall with one gate before the Residential Area, and the road east up to the edge of the data, are added; the game map has neither in full.
- Tent feet, benches, low fences and broken planks are left out.

## Unsure

- Whether the land behind the shores should stay out. The data calls it reached; I did not find where people would get up there.
- The Blacktea River south of y 1387: the banks follow the data, not the game map, and stop at y 1568.
- The road east: the brief names no exit or passage at its end. With the gate closed from the west, no drawn way leads to it. It keeps its full lines, not the paler ones for floor nobody reaches (F-03), as the remark wants the road left as drawn.
- Whether wall-107 meets the two gate walls without a step: they end at x 1409, the line stands at x 1408 as asked, and I cannot see them here.
- The low fences left out in the glade close off its two side parts; a reviewer may want them drawn.

## Checks

`svgq.py finish` still reports: free ends of ledges at the tops of stairs and of the river banks at the edge of the data; the four passages without floor explained in the handoff; the three doors inside the gold hostel; the door _2m1, called narrow, because wall-107 closes it on purpose; and drops at gold buildings, tents, towers and land that is not drawn.
