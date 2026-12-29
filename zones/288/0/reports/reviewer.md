# Review r0, Escha - Zi'Tah (288/0)

All 40 cells were looked at. One finding, medium, for the decorator: 37 bare tree trunks of the game map are not drawn.

## What I am unsure of

- **The trunks.** There is no stencil for a bare trunk. I ask for a small plain shape as the game map draws it. The editors may prefer conifers there, or bare bites.
- **The spur at (1410, 1553).** The game map draws a short spur to the east there. In the data it is a hollow tree with no floor joining it to the way, so I raised nothing.
- **The great tree in the east.** The game map does not draw it, and the west side of its outline is estimated. The small conifer inside the large outline may read as an islet with a tree.
- **The pits.** The narrow halves are drawn a few px wider than in the data so that the fill shows. The ways past them stay open. The game map has a plain ring at each. Whether there is water in them in the game is not known.
- **The drops.** `finish` lists 2264 drops with no line beside walked floor. I judged them by the height maps of the cells, not one by one: those I saw are the walkable lower slope, roots, crystals and arches over the gullies, as the cartographer's handoff says.
- **The two tunnels.** Both end in the data with no exit listed. They are drawn as covered ways that lead nowhere.
