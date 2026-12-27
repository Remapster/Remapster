# Lufaise Meadows, 24/0, round r0

No remarks and no findings this round.

## How it was drawn

- The floor and walls come from the height map: ground reached from the valleys without crossing a steep bank. The result lies on the game map's valleys. The hilltops in the walkable data are left out.
- The walls are new lines along that edge, not copies of the traced ones, which are short pieces there. `svgq diff --traced` therefore lists most traced lines as unused.
- Added to the game map: five banks inside the valleys with their ramps, two covered ways, the hut in G-6.
- The coast, the river, the lagoon and the cliffs of Blueblade Fell are lines only.

## Moved or left out on purpose

- Narrow ways are up to 1.3 px wider on each side, the bridges about 2 px wider in all.
- The square steps in the bay's north shore are rounded.
- Left out: a small rock at (999, 965), a nook at (912, 893), the three lookouts, the hut's inner wall.

## Unsure

- Hut: its two doors have no opening in the drawing, as their inner wall is left out.
- River banks and Blueblade Fell: drawn pale as places nobody can reach.
- Dead ends in G-6 and K-6: they end under rock, but the game map shows them, so they are open ways.
- Island in the south: placed by the data, not by the game map.
