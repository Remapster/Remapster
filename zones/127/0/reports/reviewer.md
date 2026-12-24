# Review r0, map 127/0, Behemoth's Dominion

All 27 cells looked at. Three findings: one medium for `compose` (the pattern in the floor's shading), one low for `compose` (ink breaks where two wall lines meet), one low for the `cartographer` (`wall-8` makes a small loop beside the crystal).

## Unsure

- **High ground.** The game map sets it off with a darker tone and hatching. The style guide has no hatching and no tone for land nobody reaches, so it is an outline here and no finding. The plateau is harder to tell from the high ground than on the game map. The editors may want to decide on this.
- **Shading pattern.** I call it medium because it can be seen on the whole map at zoom 1, though faintly. I judge its cause (steps of the height data) from the look alone.
- **Walls of crystal.** Their ends are blunt, as in the texture map; the game map draws them pointed. I left this as it is, since shape comes from the data.

## Tool output that is no fault

- `lint`: the two loose ends (813,1279 and 906,1204) are where the game map leaves the high ground open.
- `reach`: the six islands are the two strips behind the crystal and the four low rocks. Players reach none of them.
- `drops`: I looked at the spots only in the pictures of the cells, not one by one. The listed ones beside walked floor are at most 3.1 yalms and lie along banks beside drawn lines.
- `decor-check`: the crystal and the rocks lie on their wall lines on purpose.
