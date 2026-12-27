# Bostaunieux Oubliette, map 167/15, round r1

F001, fixed: the gate on the exit line to Chateau d'Oraguille has its two piers now (wall-21, wall-22), like the other three gates. Nothing else in the drawing changed. The brief's new lines are my own handoff from r0 and ask for nothing.

## Drawn
- One level of laid stone: straight built walls and one floor, from the traced lines.
- 19 cells as room outlines, each open at its doorway only. The beds are left out.
- The walls the tracing missed along the stairs to the trap door room, straight on from the lines at their ends.
- The trap door as plain floor.

## Moved or left out on purpose
- Small pillars along the corridor walls are left out (W-07).
- The piers of all four gates are drawn, which the game map does not do: a doorway has its true width (R-06, dungeon page).
- The way past that exit ends at y 752. The data's floor runs on by stairs to y 640.

## Unsure
- `svgq.py reach` judges the exit by its box of 32 px and calls the gate's 13 px opening too narrow. The way is open; the handoff exit-gate marks this as meant.
- The two doors at the ends of the stairs to the trap door room are 2 yalms wide in a way 4 yalms wide. At this scale the difference is about 3 px a side, and it hardly shows in the finished lines.
- The heights for the tone are not set. The trap door room, 6 yalms lower, has the same tone as the corridors.
