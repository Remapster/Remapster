# Periqia, map 56/10: cartographer, round r1

## This round
- F003: the shore of the east beach is one line to the end of the floor and fades evenly.
- F005: the east side of the store steps has its line; the foot is open.
- F009: the three inner doors have their true width, 8 px, between short built walls. The tunnel's north wall at _jka moved out by 1 to 2 px, to the rock in the data.
- F010: the shore lines under both rope bridges are out.

There were no remarks. The brief changed only by my own handoff notes, so nothing else in the drawing changed.

## What I drew
- The caves, the beach, the four raised banks and the coast, from the height pictures, simplified and compared with the traced lines and the game map. All of it is natural ground. 94 % of the length of the traced lines has a drawn line within 3 px.
- The edges of the four banks, which the traced lines miss.
- The two rope bridges, 9 px wide, on the upper level; the shore under them is left out.
- The ways on at the five doors to maps 56/7, 56/8 and 56/9, and the beach north to 56/8.
- The rock pillars at the cave junctions. The game map leaves them out, but people walk round them.

## Different from the game map
- Three caves have a drop beside a boulder, with a line.
- The store room in the south has its two wooden platforms.
- The islands in the sea are drawn, paler.
- The east and the south beach go on to the end of the data and fade out over the last 40 px.

## Left out on purpose
- Wrecks, crates and small rocks in the water, two pillars that touch no beach, and single low boulders.
- The narrow clefts at (886, 1158) and (840, 1228), and the small side recesses at the three inner gates.

## Checks
- `lint` names five stubs: the short walls at the inner doors, 3 px long on purpose.
- `reach` names islands and three ways that lie in water; the handoff says why.
- `doors` names three. _1ks is open: the two lines it names are the side walls of the corridor. _jkm and _jkn lie in the decks of the rope bridges and need no opening.
- `drops`, in the round before, listed 141 places beside walked floor. I went through those of 1.8 yalms and more that are at least 3 yalms long: they are wreckage, pillars, gate and bridge frames, low boulders and the store steps. I did not look at each of the smaller ones.

## Unsure
- Whether people can wade through the water, about 1 yalm deep. If not, the long east and south beaches are cut off and should have paler lines.
- Whether people can get onto the boulder at (878, 1234). I drew it as solid rock, as the game map does; the brief lists floor on it (P36).
- The short beach strip north at (1052, 944): its shape past the edge comes from the game map and a view from above, not from measured heights.
