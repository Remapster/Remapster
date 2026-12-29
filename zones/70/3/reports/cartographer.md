# Chocobo Circuit, 70/3: cartographer, r1

## Findings
- F002, fixed: the counter's wall line `wall-1` is out and the floor is unchanged. The decorator draws the counter (F003); the handoff gives the line of its front.
- F004, fixed: the way out to Bastok Mines now has solid sides that fade out (`data-covered="no"` on `floor-2`).

The brief changed only by taking in handoff entries from r0. Nothing in the drawing depended on that.

## The drawing
- One floor on level 0, laid brick, with built walls: the north hall with its two alcoves, the bent corridor and the south hall. The five traced lines are one wall, `wall-tec1b3`.
- The north-west double door is open, with a short way of about 34 px past it.

## Moved or left out on purpose
- The corridor opens at its full width. The doorways are narrower, but their jambs are too small to draw.
- The south-west wall of the south hall runs straight along the hall floor, about 2 px inside the traced line. The ticket window niches are left out.
- The trophy recess and the closed staff door behind the counter are left out, and so is the low octagonal platform.
- Nothing is drawn for the cornice in the south hall.

## Unsure
- The Bastok Mines exit rests on the game map's label and arrow and on the door. The data lists no exit there (F001, for the data).

## Checks
`svgq.py finish` lists two drops of 1.0 yalm. They are the front and back of the counter, which gets no wall line (F002). The halls count as an island because the data lists no exit; the handoff marks that as meant. Lint and doors are clear.
