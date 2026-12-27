# Bhaflau Thickets, map 52/2, round r0

There were no findings and no feedback.

## What is drawn
- The valley on the mainland, the way south and the hollow at its end; the floor of Tandjana Islet.
- Six covered ways: Jade Sepulcher, Mamook (two), Halvung, Alzadaal Undersea Ruins, and the south tunnel.
- The coast of the mainland and the islands, along the ink line of the game map.

## Moved or left out on purpose
- The wooded high ground is left out, though the data counts it as floor.
- The islet's east coast is moved out by up to about 60 px, so that land lies over two tunnels.
- The islet has a ledge at x 792 that the game map does not draw (a drop of about 2 yalms).
- The two tents in the south hollow are plain floor.
- Few traced lines were copied. Most are steps in the high ground; those beside the floor guided the walls.

## Unsure
- The valley's south-east edge, from (1064, 1212) to (1114, 1230): only the game map shows it.
- The islet's south-west edge: the ground goes on flat there.
- Whether people can jump down the ledge on the islet.
- Whether the hollow on the islet holds water.
- Where the south tunnel leads.

## Checks
- `svgq.py lint` names five open ends: four of the coast, one at the pool.
- `svgq.py reach` names three islet exits, as islet and mainland are not joined.
- `svgq.py doors` names all three doors; see the handoff.
- `svgq.py drops` lists many drops with no line, from the high ground and the tunnels. I read the tallest, not each one.
