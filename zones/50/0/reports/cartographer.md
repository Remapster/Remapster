# Cartographer, map 50/0, round r0

Drawn new from the measured heights, over the game map. The whole drawing comes from `scratch/draw.py`.

## Remarks

- **arch-tops**: followed. The walls bow 4 px inwards at the gates where the game map draws the arch top, nowhere else. F007 stays fixed.
- **colosseum-own-map**: followed. Nothing of the Colosseum is drawn; the low way ends open at its gate.

## Earlier findings

- **F006**: kept. Both low ways west of the ports are open at their gates.
- **F007**: kept, see arch-tops.

## Left out on purpose

- The two ferries (rooms 569 and 570) and their gangways: boats at a quay, not on the game map.
- Outlines of shops 563 and 564 and of the small buildings on the squares: gold on the game map.
- Carts, stalls, rails, posts and the fountain's low steps.

## Added from the game map

- The sea walls beside the ports, and the wall lines that run on past the west and east gates.

## Unsure of

- The ways between the blocks are drawn as covered ways, as the game map shows them. In the game some have open sky at their ends.
- The closed gateways of the upper walk are drawn as small recesses, which the game map leaves out.
- The three pieces of upper walk nobody reaches, over and beside the temple rooms: light lines, with floor.
- The ferries, if the editors want them as rooms.

## Checks

`svgq reach` still names corners of the room outlines as islands: it measures an open outline by its hull. `svgq doors` names the doors of the ferries and gold shops, which are not drawn, and _1e7 and _1e9, which lie under the upper walk. The drops it lists are furniture, small buildings and the open pier ends.
