# Pashhow Marshlands, 109/0, round r1

F001: fixed. The mound wall-t6f5a0 at the mouth of the western way is gone, and the floor runs on over its place. Nothing else in the drawing changed.

## What I drew
- One floor of natural ground, on level 0. Its wall follows the bank round the low marsh, taken from the height map at -23.3 yalms and simplified to whole px.
- The traced lines break up along the banks, so the long walls are new lines with ids of their own. `svgq.py diff --traced` therefore counts most traced lines as dropped, although the new walls run along the same banks.
- The five pools are cut out of the floor.
- The three exits are open, each with a straight piece of 34 px behind its zone line.
- 28 steep mounds in the mud and the outpost house, as closed outlines with traced ids.

## Left out on purpose
- The grass behind the banks, the hill southeast of Hexmarsh, piece P2 and the row of stones near (740, 1220), as the surveyor advised.
- Tree crowns, mounds under 30 square px, and the mound of F001.
- The bends of the exit ways past the zone lines.

## Unsure
- The mounds are not on the game map. If they clutter the map, their outlines and the holes in the floor can both go.
- The house has a door on its northwest side. The data has no floor inside and lists no room, so I drew it closed.
- The game map may sit off the data by some px, so all positions come from the data.
