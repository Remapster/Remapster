# Review r0, map 173/2 (ticket #350)

No new findings. F003 is fixed: the new trim shows the rock bridge.

**The ticket.** Both pits at the east end are one closed line, filled up to it, with no red arrow and no fill or edge by the decorator. They carry `data-pit`, not the `data-hole` the ticket asks for, so they are brown and darker than a hole. That is right: W-12 names these two pits as its example and ranks before the ticket, and the walkable data of this map has no floor at their bottom. The view of the whole zone I made did not show the bottom, so for the other maps I go by the style guide.

Unsure of:
- **Red arrows at the ledges.** E-09 gives a one-way drop at a ledge a red arrow. The north shelf (L-7, about 4 yalms) and the two galleries (about 5.5 yalms) have none. I could not tell from the data whether people can jump down there, and the ticket leaves the rest as it is, so I raised nothing. Someone in the game could check.
- **Gallery edges.** The walkable data has gaps between the rock columns through which the galleries join the hall. The heights and the game map show an edge, so the lines stay. Worth a check in the game: (968, 1046) and (992, 1054).
- **The four rock humps in the hall** (K-8), about 4 yalms high, are not drawn; the game map leaves them out too.
- **The checks.** Door _4t2 is the shell, so it needs no opening. The drops check lists 68 spots with no line, the tallest 4 yalms. The tallest lie on the loop past the zone line, which is left out on purpose. I did not look at each of the others.
