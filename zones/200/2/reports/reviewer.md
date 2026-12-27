# Review r0 of map 200/2, Garlaige Citadel

The map is good as it is. One low finding, for compose: two wall ends beside holes are not square.

## Unsure

- **One-way arrows at 42 % of their size** (I-7, G-10). L-06 wants a stencil in its own size, and the decorator asks for a decision. I raised no finding: the corridors are 12 px wide, a full-size arrow is 40 px high and would lie across both walls. At this size the head just fits between the walls, and the ledge stays visible. The editors may want a rule for narrow ways.
- **Holes at doorways** (G-8). The holes at (926,976) and (928,1005) lie right at the sills of two doorways, so the doorways look nearly closed by the holes' lines. The 3D view shows the same, so I left it.
- **Four holes in the south-west** (F-9). Between them the way is only 1 to 3 px wide, in the data as on the map. It leads to a dead end.
- **Corridors the game map does not have** (H-6, I-5, I-6, I-7). They are real floor and lead to the only exit, so they belong on the map.

## Tools

`lint` and `doors` report six spots. All are fine: the doors _5kn, _5ko, _5ke and _5kf hang 6 yalm over open gates, and the gap at (852,806) and the loose end at (922,1012) are sides of doorways. All 45 drops listed have a line just off them.
