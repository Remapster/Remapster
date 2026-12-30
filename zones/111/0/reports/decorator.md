# Report, decorator, 111/0, r0

Changed in this run
- Feedback dry-hollows-no-water: pond.north, pond.middle and pond.south are out of decor.svg, with nothing in their place. They had no edge of their own. In the preview all three hollows are brown.

Unchanged
- labels.json, with the places of z33a and z33c as changed on master.
- Feedback psoxja-one-arrow: each of the six exits still has one arrow and no leader.
- F001, F002, F003: nothing they concern was touched. As before, F001 holds only in part: the middle tower's arrow is long and crosses terraces, as the feedback asks.
- The sea, the towers with their stairs, and the four other exits.
- The ticket's reason (#282) concerns compose and the drawing; nothing in the decor needed a change for it.

Checks
- Leaders and decor-check: OK.
- Labels: 3 of 11 do not pass, all left as they are.
  - North tower's Pso'Xja (z33c): the grid line at y 704 runs through the top of the name. Its place comes from master.
  - East tower's Pso'Xja (z338): the grid line at y 1344 runs between the name and its map number. Higher up, the arrow's head would touch the edge of the ground.
  - Sea of Shu'Meyo: its box is 0.3 px from the coast line; in the preview the letters stand clear. Its place comes from the earlier regeneration ticket.

Unsure
- One-way drops: the data shows drops of about 15 yalms at ten places on the ledges, each with an unseen wall at its top. I drew no red arrows. Somebody who can try it in the game should confirm; the places are in handoff.json. I did not look one by one at the shorter drops of 1.7 to 2 yalms.
- compose writes a map number under each Pso'Xja name (E-04), while psoxja-one-arrow says the names have none.
- Where the sea ends in the north and south is still my choice: no source shows a shore there.
