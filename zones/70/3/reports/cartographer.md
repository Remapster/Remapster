# Chocobo Circuit, 70/3: cartographer, r0

There were no remarks and no findings this round.

## Drawn
- One floor on level 0, laid brick, with built walls: the north hall with its two alcoves, the bent corridor and the south hall. Walls are ruled straight, mostly at 45 degrees, on whole px.
- The five traced lines became one wall, `wall-tec1b3`. The traced lines across the two corridor mouths are gone (doorways-open).
- The front of the counter is one wall line, `wall-1`, as on the game map (counter). It is 1.0 yalm high. The floor behind it stays.
- The north-west double door is open, with a short way of about 34 px past it (bastok-mines-door).

## Moved or left out on purpose
- The corridor opens at its full width. The doorways are narrower, but their jambs are too small to draw.
- The south-west wall of the south hall runs straight along the hall floor, about 2 px inside the traced line. The ticket window niches are left out (ticket-windows).
- The trophy recess and the closed staff door behind the counter are left out, and so is the low octagonal platform (round-platform).
- Nothing is drawn for the cornice in the south hall (no-upper-floor).

## Unsure
- The Bastok Mines exit rests on the game map's label and arrow and on the door. The data lists no exit and has no floor behind the door. The game map draws the wall closed there.
- The style guide gives counters no line outside rooms. This one is drawn because the game map draws it and it bars the way.

## Checks
`svgq.py finish` is clear. Its reach check first reported two islands, the halls and the floor behind the counter. Both are marked as meant in the handoff: the first because no exit is listed, the second because the counter closes it off.
