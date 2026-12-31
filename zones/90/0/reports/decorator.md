# Pashhow Marshlands [S], 90/0, round r0: decorator

One remark and two findings, all done. One more fault was found and put right.

## Changed
- road-in-bay-f11 and F001: the short road in the bay at F-11 is drawn, 8 px wide with rounded ends, as a piece of its own.
- F002: the boulders at H-5 now stand in the gap between the two ends of the bank, the larger one at 998,657.5.
- The maw at K-8: the name Pashhow Marshlands [S] is taken out. It came over from the original and named this zone itself. The right name, Pashhow Marshlands, keeps its place and now has the leader.
- All else is as it was: ponds, older roads, gates, hut, tower, marsh names and exits.

## Unsure
- Maw: the regeneration brought the wrong name in, so the next one may bring it again. The dot of the leader is 5.6 px from the wall, as on the original.
- Boulders: the marks are larger than the real rocks, which are about 2 px wide. When they open is not known.
- Outpost: the name stays out, because the guard house is gone, nobody can enter the new tower and this game map does not print it. An editor may want it, as the campaign fort marker stands there.
- Whether people can enter the hut at F-5 was not checked.

## Checks
- `svgq.py labels`: all 10 labels clear.
- `svgq.py leaders` names the dot of the maw's leader, see above.
- `svgq.py decor-check` names the gates, the hut and the tower, because they lie on walls. That is meant.
