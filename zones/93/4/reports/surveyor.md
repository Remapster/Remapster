# Report: Ruhotz Silvermines, map 93/4, round r0

There is no feedback and there are no findings.

## The trim

One trim, `mine`: the map has a single storey of tunnels and chambers.

| operation | what | why |
|---|---|---|
| `notfloor` | everything at 27 to 33 yalms | the data counts tops of the rock vault, timber frames, scaffolds and the hut as floor. It also takes the last steep strip along some rock walls |
| `cut` | more than 3 yalms over the floor | the rock ceiling, with the frames, scaffolds and hut |
| `drop` | four rock doors | floor runs on under them |
| `drop` | two plank shelters in the east chamber | floor runs on under them |

The cover passes: 99.4% visible, and no patch of 20 square map units or more is missing. The `notfloor` operation takes about 100 of 1,599 square map units out of the count. Before it the cover was 93.3%. The outline agrees with the game map.

## Not sure

- The `notfloor` box spans the whole map and goes by height alone. I checked it at sample points and in the pictures, not piece by piece. Strips along the walls of the chambers go with it.
- West of the plank deck the game map draws the large cavern going on. This map's data has no floor there, so how to draw that side is open.
- The rock door at (240, 296) is drawn as open. I could not tell from the data whether it ever opens.
- The hut at (266, 320) is not shown. The game map does not draw it.
