# Survey of Wajaom Woodlands (51/0), round r0

## Trims

- **land**: the open ground. Trees, bushes and grass are removed, since they hide the ground everywhere, and so is the far scenery nobody reaches. A cut 3 yalms over the ground takes the tower tops and the tops of the ruin arches. 99.9% of its floor shows.
- **tunnels**: the 14 tunnels to Aydeewa Subterrane (10), Mamook (3) and Halvung (1), which run down under the ground. Everything else is dropped by name, and the cut opens their ceilings. 99.4% of its floor shows.

The cover passes: 99.9% of all reached floor shows in one of the two.

## Not floor

- The surface of the sea in the north-west (`goz_umi`). The data counts it as reached floor, 2042 square map units of it.
- The tops of the ruin arches (`nazo_arch`).

## Wall lines

Tried on the land trim: `waist_yalm` 0.6, `reach_yalm` 4 and `gap_yalm` 8. Each changed the length of the lines by less than 2%, so the defaults stay. Many banks along the ways still have broken lines.

## Remarks and findings

None this round.

## Unsure

- The data counts nearly all the high ground beside the sunken ways as reached. The game map draws only the ways. I left it as floor and did not check whether players can get up there.
- Judenah Signal Tower is cut down to its foot. If its shape is wanted in the picture, a `keep` on `goz_toudai` brings it back and hides the floor inside.
- The hill of Zfech Rise is removed with the far scenery. The game map draws it as mountains; there is no floor on it in the data.
- The game map could not be lined up with the data by the tools. By eye, the watchtowers and the ways fall in the same places.
