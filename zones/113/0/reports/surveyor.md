# Cape Teriggan, 113/0: report of the surveyor, r0

## Trims

- **field**: the open land, nothing removed. It targets all floor except the tunnels. Visible: 99.5 %.
- **tunnels**: the seven tunnels, each opened by one `cut` 3 yalms over its floor, inside a box. Visible: 99.5 %.

All floor: 99.5 %; the cover passes. One trim with a cut over the whole map passed too (98.6 %), but it cut away hills in the middle of the field and left the tunnel mouths hidden, so I did not keep it.

No `scenery`, `notfloor` or `tracing` is set. I tried `waist_yalm` 0.5 and `cliff_drop_yalm` 0.5 on field; the line count hardly changed (178 to 177 and 173).

## Still hidden

- Three patches nobody reaches, ground buried where terrain tiles overlap (`floor-not-shown`).
- In field, a strip of hilltop at (200,212) under the next hill, a small one at (229,229), and specks under trees and tufts.

## Remarks and findings

There was no feedback and there were no findings, so there is no `replies.json`.

## Unsure

- The hilltops count as reached floor in the data. I believe nobody gets up there, judging by the cliffs and the game map, but did not prove it. They stay in the count (`hilltops`).
- The shore: there is no water surface in the data, so its line is read from the colour and height of the sand (`shore`). The brief lists a patch of water there, the water command finds none.
- The low ledges on the sand have no wall lines (`low-ledges`).
- What the dead-end tunnel is for (`dead-end-tunnel`).
