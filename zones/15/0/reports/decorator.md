# Decorator, map 15/0, round r0

This round changed only the six trees. There were no remarks.

## Findings
- **F002**, fixed: the six trees are now the bare tree with a straight trunk (`tree-bare-3`), as the regeneration ticket asks. Their feet moved by up to 15 px, so that the taller crowns keep clear of the roads, the rocks and each other. The ticket's part about burrow hills is for map 105, not this one.

## Drawn
- **Roads**: seven light bands, their middle lines traced by eye on the texture map. They are 6 px wide with soft edges; in the game they are about 4 to 5 px.
- **Hills**: eleven hill stencils in the four closed hills of the valley, about where the game map has its arcs.
- **Trees**: six bare trees, in the three places where the game map draws them.
- **Boulders**: rock stencils over the five small outlines from the cartographer's note.
- **Label**: Aulgung Pass, as a region on two lines like the game map, moved up 41 px so that no grid line runs through it.

## Not drawn
- Water: neither the brief nor the game map has any.
- Stairs and one-way arrows: I saw no flight and no drop inside the drawn floor on the texture and height maps.
- Exits: the brief lists none.
- "Konschtat Highlands" is only the title on the game map, so it is no label here.
- Martello and conflux markers are icons of Remapster, not part of the drawing.

## Unsure
- L-05 says roads the community asks for come later. I drew these because the game map shows them; they can be taken out by their ids, `road.*`.
- The rock stencils are larger than the smallest boulders.
- The game map's trees do not stand where the texture map has trees. I followed the game map.
- All six trees are the same stencil, since only `tree-bare-3` has the straight trunk of the game map. They differ in size, and two are mirrored.
