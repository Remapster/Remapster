# Port Windurst (240), map 1: cartographer, round 1

There were no notes and no findings this round.

## What I did

- **Floor (level 0).** I built it from the walkable floor, joined with the street floor next to it (warehouse floors, gate-tower bases, ship decks, the unreached parts in the brief). I left out the Blacktea River channel, which the data does not flag as water, and cut the floor at the four exits. Then I split it into area groups. The grassy heights over the western shore are field floor; everything else is built floor.
- **Walls.** Walls run along the floor's edge (sea, river, cliffs). Each one keeps the id of the street traced line it lies on, or is `auto` where no traced line was close. I added:
  - the cliff between the heights and the town;
  - the warehouse blocks;
  - the drop from the plaza to the Orastery ring pier;
  - the edges of the upper floors.
  
  I looked at each area in the preview and removed the stray pieces: the tree tangle at the west gate, the jagged lines round the Consulate, and the inner lines of the Orastery terrace and the Fishermen's ship deck.
- **Level 1.** The Orastery's round terrace, the Air Travel Agency roof with its stair, and the raised deck of the Fishermen's Guild ship.
- **Rooms.** All seven rooms the brief lists have outlines. 408, 409 and 410 are turned blocks, drawn by hand so that each outline passes through its doors. 413 is three cabin rectangles. 416 is the square platform.
- **Context.** The roads past the West Sarutabaruta, Windurst Waters and Windurst Woods exits. Nothing is drawn past the Residential exit.
- **Left out on purpose.** The zigzag over open sea to room 416, and the bowsprits.
- **Added that the game map shows but nobody walks.** The lighthouse island, and the four small offshore structures (two plank rafts, two round moorings).

## What I am unsure of

- I filled the square holes in the heights' data as land. The data's own edges there have no wall.
- The Consulate's outline is estimated from the texture. Its inner door `_6o4` is not on the outline.
- Rooms 412 and 413 have no doors in the data, so their closed outlines make reach report islands. This is most visible at the Fishermen's ship.
- The game map shows a broad strip of land between the Orastery and the shop piers. The data has only sea floor there, so I did not draw it.
- The game map seems shifted against the data by roughly 20 to 40 px, so I took the shapes from the data.

## Round 2

- **F004:** drew the Blacktea River banks from the traced bed line wall-t10d68, as natural edges.
- **F001:** the town floor now ends on the Windurst Waters exit line, and the context road starts on the same line.
- **F002:** outlined Shiva's Gate bastions from their traced lines, squared off.
- **F006:** replaced the knot at the foot of the Fishermen's cliff with one cliff line and filled the strip of sea under it.
- **F007:** both mooring rings now have an open well.
- **Also fixed:** the Orastery building wall I added in round 1 ran across doors _6o0 and _6o1. They are now open, so the ring pier can be reached through the Orastery again.
- **Expected islands in reach:** with the cliff knot gone, the western heights and the gate bastions now show as islands. They are raised floor separate from the town's walkable floor.
