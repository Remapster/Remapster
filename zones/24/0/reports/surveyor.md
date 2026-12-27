# Lufaise Meadows, map 24/0: surveyor's report, round r0

There was no feedback and there were no findings.

## The trim

One trim, `field`: the map has one level. It shows 99.86% of the walkable floor (98% is needed).

What it removes:

- **Trees**, by mesh name. Their crowns hid most of what could not be seen.
- **Rock over six tunnels**, by cuts in boxes: the ways to the exits at (607, 1104) and (767, 1200) px, the north end of G-6, J-8 to K-8, K-8 and K-6. At four mouths the hill above also counts as floor, so those cuts use a fixed height.
- **The roof of the hut in G-6**, over its floor.
- **The roofs of three lookouts** (F-7, H-8, H-10), over their platforms.

One cut 3 yalms over the floor of the whole map was tried first. It passed with 98.1%, but emptied the hills between the valleys and left half trees, so it was dropped.

## Wall lines

The settings are the defaults. There are many short strokes on the hills. `shortest_line_yalm` 14 took the lines from 1424 to 348 and more than halved their length, too much to lose. `waist_yalm` 0.6 and 2 changed almost nothing.

## Floor that does not show

- A few square map units of hilltop over the tunnel mouths. Tunnel and hill cannot both show there, and the tunnel is the way people take.
- The ground under the three lookouts, about 5 square map units in all.
- Three patches nobody reaches, 94.6 square map units in all, beside the two western tunnels. By their place and height they are the hill over the tunnels, cut away with it. They were judged from the top view and the heights, not visited in 3D.

## Unsure

- The game map does not draw the tunnel from J-8 to K-8: it shows its two ends as dead ends. The data has a walkable tunnel between them, so the trim shows it.
- The walkable floor has square edges and covers high ground between the valleys. I took it as the data gives it and did not mark any as no floor. Whether players can stand on all of it is not known.
- The trees were checked in 3D in a few places only; the rest went by mesh name.
