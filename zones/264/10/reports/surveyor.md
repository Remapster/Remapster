# Survey of 264/10, Yorcia Weald [U], round r0

## The trim

One trim, `woods`. The cover passes: 99.3% of its target and of all counted floor is visible.

- Removed: the leaf roof and tree crowns; trees, trunks, arching roots, stumps and fallen logs; bushes and ferns; two high roots over the hollows at (195,275) and (260,275).
- Marked as not floor: everything from 3 yalms up, which is the green tops of the banks and the tops of stumps, logs and roots.
- The wall lines use the default settings. Lower banks (`waist_yalm` 0.6) and longer lines (`shortest_line_yalm` 12) were tried and were no clear gain.

There was no feedback and no finding to answer.

## Please check: the bank tops

The 99.3% is measured after about 5280 of 7690 square map units were taken out as not floor. Before that step the same removals showed 99.7% of the floor, bank tops included, so the pictures hide nothing either way. What the step changes is the wall lines: with the tops as floor, most banks had only broken lines.

The data calls the tops reached, but it did not test that (`reach` is off, slopes up to 50 degrees count). The banks look too steep in the 3D views. I did not measure an easiest way up: that check was too slow and I stopped it. If players do get up, remove the `notfloor` operation; nothing else has to change.

## Also unsure

- The limit of 3 yalms is a choice. The highest way seen is at about 2.7, at the junction (286,272). A low part of a bank can count as floor at the edge.
- The game map is faint and could not be lined up with the data, so it did not help to confirm the shapes of the ways.
- The wall lines miss some banks and close the way at (231,287); see `handoff.json`.
