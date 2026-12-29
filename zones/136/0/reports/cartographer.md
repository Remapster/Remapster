# Beaucedine Glacier [S], map 136/0, round r1

There were no remarks. Four findings, all fixed:
- F004: the three ledges with a straight end have no floor any more.
- F006: the three shafts are drawn as holes.
- F002: the two stubs are gone; the lines there are joined.
- F005: the lone line in the south-west is gone.

## Done
- The land is terraces about 20 yalms apart. Every cliff between them is one simplified line from the height map, and the floor ends exactly on it.
- Five ramps are open between their two side lines.
- Three pits are marked as pits.
- Six stone towers have a round room and a covered flight.
- The way to Xarcabard [S] runs as far as the data and the game map have it. The tunnel to Batallia Downs [S] is a covered way.
- Cliffs beyond the walked floor have paler lines.

## On purpose
- Lines of my own replace the traced ones, which were broken at many places. `diff --traced` therefore lists many traced ids as dropped.
- The way ends at a steep bank at (1267, 850) and (814, 1331), though the game map shows both going on.
- Three ledges in the brief's table of floor nobody walks have no floor: (864, 865), (881, 1289) and (1082, 825). They open flat into high ground that stays out (F004).
- The hole at (979, 1231) stands 1 to 2 px off its true place, just clear of the cliff line.
- Snow drifts, boulders, black structures and gate posts have no lines.
- The snow over the tower flights (level 1 in the brief) has no piece of its own, so that the covered ways show.

## Unsure
- The coast north of y 856 and south of y 1312 is from the game map only.
- Whether the snow drifts, about 4 yalms high, need ledges.
