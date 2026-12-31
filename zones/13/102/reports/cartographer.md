# Report, r0, map 13/102 (Mine Shaft #2716)

No feedback and no findings were open. There is no game map, so shapes come from the texture, height and floor data.

## Drawn
- West tunnel and east tunnel: natural walls and natural floor, along the rock's edge in the picture. False strokes across the way are gone and the gaps closed.
- Deck: laid floor with straight edges, taken from the picture, as the tracer has no line there. The unseen walls along it lie on these edges.
- Exit z0d0 to Newton Movalpolos: open at x 800, with a short way past it.
- Gate _0d0: open, 44 px wide between the palisade's two sides.

## Moved or left out on purpose
- The tunnel west of the exit, about 340 px.
- The 8 px strip of deck west of the palisade: the step in the deck's outline stands at the palisade.
- Rock columns, the backdrop of the pit, and things on the floor (plates, crates, table, mine carts). The two drops that `svgq.py finish` still lists are the carts.

## Unsure
- Whether the tunnel west of the exit should show.
- Whether the north-east tunnel should be closed: the data ends there with no exit. It is drawn closed (E-01).
- Whether the pit round the deck should show. It is left as bare paper.
- Whether the gate needs a marker.
