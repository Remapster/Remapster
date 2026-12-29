# Report, 66/5 Mamool Ja Training Grounds, r2

## This round

- F003, fixed: the two sides of the gully run on under each of the 28 footbridges, as short faint lines on `walls-hidden`.
- F004, fixed: the ways past the three passages are marked as covered, so that their sides are dashed.
- Nothing else in the drawing changed. F001 (r1) stays as it was settled: the footbridges reach from the ledge to the wall.

There are no remarks. The map was new in r0: three pool chambers and the tunnels between them.

## Drawn

- All ground is natural and has uneven walls. The three passages, to 66/2, 66/4 and 66/6, are open, each with a short way past the edge. All nine doors are open, and the tunnels run on under their gates.
- Ledges round the pools, which the game map leaves out: the way along the wall lies 2 to 4 yalms above the bank. Two ramps in each chamber are left open.
- 28 log footbridges, as small pieces of laid floor.
- Two short ledges at steps of about 1.3 yalms in the tunnels, at (858, 790) and (1111, 1243).

## Moved or left out on purpose

- In the chambers the wall stands at the foot of the cliff. The game map's outline runs up to 7 px further out, round a shelf about 8 yalms higher that nobody reaches.
- Each footbridge is drawn as wide as the way, up to the wall. The logs are only 5 to 6 px wide, with a low nook behind them that is a dead end. With the nook drawn, the lines ran into a dark blot.
- The pools have no edge line: that is the decorator's (S-04).
- The bank against the east wall of the small cave at (1128, 1178) has no line. It rises gently, but for some 6 px with a step of 1.3 yalms at its south end.

## Checks

- `reach` and `doors` are OK.
- `lint` names two loose ends: the free ends of the two short ledges, which are meant.
- `drops` still lists 84 without a line and 3 with a line just off. Those looked at are the pool shores, the back of the shelves, the outer side of the footbridges and the bank in the small cave.

## Unsure of

- Whether the shelves should show as floor behind a second line, as F-03 could be read. F-05 (hilltops nobody can reach) was followed.
- Whether the two short ledges in the tunnels are worth their lines.
