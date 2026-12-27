# Lebros Cavern, map 63/5, round r1

## This round
- F002, fixed: the seven lava pools are closed walls with the floor cut out. The lava is the decorator's.
- F001, partly: main floor 40.21 and highest 70.21 are set, but the north tunnel still has the tone of the caves. compose treats the cavern as one tone area. A main floor of 32 or lower brings the shades, but makes the caves almost the colour of the paper, so I did not use it.

## Drawn
- All tunnels, caves and the hall as natural ground with uneven walls, from the traced lines, simplified. Everything is one floor on floor-L0.
- The cleft as four pits, with the two bridges, the sloping path and the walked ledges between them. Its rim, which has almost no traced line, follows the rock in the texture.
- Both passages open, to 63/4 (north at 928, 1024) and to 63/9 (east at 1024, 1440), with 40 px of floor past each.

## Moved or left out on purpose
- Ledges, path and bridges are wider than in the data, and the door waists are 10 px instead of 7 to 8, so that floor shows between the lines.
- The four end caves share one shape, and so do the four lava chambers.
- Left out: the false lines at the lava sheets' edges, the crumbs on the cleft walls, a small nook at (860, 876).

## Unsure
- The cleft as pits differs strongly from the game map, which shows a plain passage. The data says nobody walks there.
- The crumbs on the cleft walls count as reached in the data. I looked at the longest, south side x 806 to 866: it lies about 5 yalm above the ledge of the west bridge, with bare cliff between. The others I left out on the word of the surveyor and the pictures.
- `svgq.py doors` reports "wall through" at the nine inner doors: the door boxes are wider than the tunnel there.
- `svgq.py finish` also lists drops with no line: mostly small bumps along tunnel walls and the crumbs.
