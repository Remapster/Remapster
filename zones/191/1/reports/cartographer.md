# Dangruf Wadi, 191/1: cartographer, r0

There were no remarks and no findings.

## What was drawn
- One level of natural canyon floor, with the 25 main traced wall lines round it. The lines were simplified, the gaps in the trace closed and stray ends cut.
- Three built stairways under rock as covered ways: the long one in the north-west that the game map shows faintly, and the two that lead to 191/14.
- Short ways past the two exits and the three passages.
- Ten holes in the floor for the four large and six small hot pools.

## Left out or added on purpose
- Boulders inside the chambers and the rocks beside the pools have no line, as on the game map.
- The five stray pieces of ground the surveyor named are left out.
- The way to North Gustaberg and the canyon and stairways in the west are walkable but missing on the game map. They are drawn.

## Checks
- `svgq.py finish`: lint, reach and doors are OK; both exits and all three passages are reached.
- It lists 1285 drops with no line beside walked floor. I did not look at each one. The tallest 15 and those longer than 14 px are boulders, or the sloping rims of the chambers, which the data counts as walkable.
- The drawn floor was compared with the walkable floor. The only large differences are the pools, the rocks beside them, and the covered ways, which are separate pieces.

## Unsure
- Whether the way to North Gustaberg and the western loop should be covered ways, since the game map does not show them. They are open to the sky, so they are drawn openly.
- The three pointed spurs at (1110,970), (982,1076) and (1290,1322): walkable in the data but steep, and hardly on the game map. They could be cut straight.
- The pool outlines come from the texture by eye, to about 1 or 2 px.
- The small puddles have no hole.
