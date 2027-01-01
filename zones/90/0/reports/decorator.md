# Pashhow Marshlands [S], 90/0, round r0: decorator

One finding, done. The one remark was done already and still holds.

## Changed
- F003: each of the four gates now has two thin ink lines across its gap, so that it reads as shut. They run from block to block and are plain between, as players open these gates by examining them. The 3D views show all four gates shut.
- road-in-bay-f11: nothing to change. The short road in the bay at F-11 lies where the remark asks for it, 8 px wide with rounded ends, joined to no other road.
- All else is as it was: blocks beside the gates, ponds, roads, hut, tower, boulders, names and exits.

## Unsure
- Gates: the gap is only 6 px wide, and about 3.5 px show between the outlines of the blocks. At normal size the lines and blocks run together into one closed bar, and the two lines show only when enlarged.
- Gates: that they open when examined comes from the ticket. The files here do not show it.
- Maw at K-8: the dot of the leader is 5.6 px from the wall, as on the original.
- Boulders at H-5: the marks are larger than the real rocks. When they open is not known.
- Outpost: the name stays out, because nobody can enter the new tower and this game map does not print it. An editor may want it, as the campaign fort marker stands there.
- Whether people can enter the hut at F-5 was not checked.

## Checks
- `svgq.py labels`: all 10 labels clear.
- `svgq.py leaders` names the dot of the maw's leader, see above.
- `svgq.py decor-check` names the gate blocks, the hut and the tower, because they lie on walls. That is meant. It names none of the new lines.
