# Surveyor's report: 292/102, Reisenjima Henge, r0

One arena, a clearing in a bamboo wood, with one level and no rooms or exits. There is no game map to compare with.

## The trim

`arena` shows the whole floor. It has two operations:

- `cut`, 3 yalms over the floor: the crowns of the bamboo hid a quarter of the arena, all along the rim.
- `keep`, the nine ground meshes: outside the rim the ground rises over the cut. Without this it was cut open and showed false edges to nothing.

## Cover

It passes: 99.99 % of the floor is visible (74 % before the cut). "Floor no picture shows" lists ten patches, 425 square map units in all, and nobody reaches any of them. The largest lies under the rock in the southwest. The others are small strips outside or along the rim; I left them.

## Wall lines

The preview gives one line, the east side of the rock in the southwest. The rim gets none, as the ground has no step there. I tried `reach_yalm` 6 with `waist_yalm` 0.4: nothing changed, so I left the defaults. The cartographer has to take the rim from the edge of the floor in the data (handoff `rim-has-no-line`).

## Remarks and findings

None in this round.

## Unsure of

- The rim: the edge of the floor data is stepped and notched, and nothing on the ground shows why it stops there. It runs about along the front row of bamboo, by eye.
- The ground outside is kept in the pictures and looks just like the arena. If that misleads the later roles, take out the `keep`; the cover passes without it too.
