import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="One clearing, closed all round: a bamboo wood on the north, west, south and north-east, a stone wall in the east with pale courts behind it. The outline follows the floor data, all lines join, and the floor is free of clutter. Only one blemish, for compose: four pale wall ends are cut off square."
d['remarks']={"decorator:wood-round-the-arena":"followed: the 3D views show bamboo stems right behind the rim on the north, west, south and north-east, and wood-bamboo is drawn along all of it with the bamboo stencils; along the stone wall in the east the wall stops people, so none is needed there"}
d['new']=[{"role":"compose","cell":"N-8/a2","box":[1728,1012,1836,1084],"ids":["wall-tc46ee","wall-t10651","wall-tcc450","wall-tf0f04"],"severity":"low","category":"design","title":"Four open ends of the pale stone walls are cut off square",
"text":"W-10: a wall line that ends in the open tapers and is never cut off square. These four ends touch no other line, but map.svg draws them at full width with a flat end: wall-tc46ee at 1756,1022, wall-t10651 at 1828,1074, wall-tcc450 at 1621,1783 and wall-tf0f04 at 1785,1821. The other ends of wall-t10651 and wall-tf0f04, at x 2048 outside the frame, do have the taper. Right: each of the four narrows over its last 28 px, or as W-10 has it for short built walls. The lines in drawing.svg are plain, as they should be. Also in: M-14, N-14."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of 291/105, Reisenjima

The map is one clearing, closed all round. All 93 cells were looked at. One finding, low, for compose: four pale wall ends are cut off square (W-10).

## Routes

The map has no exit, passage or named place, so the walk starts at the portal marker on the floor.

- Portal marker (G-8) north to the head of the clearing (J-3, K-3), by H-7, I-6, J-5: open floor all the way, the rim closed, bamboo says why it ends. Nothing raised.
- Portal marker west to the corner at C-10, by F-9, E-9: open floor; the tongue of bamboo in E-9 reads as the edge of the wood. Nothing raised.
- C-10 along the south rim to the stone wall (M-13), by D-12, G-13, J-13, L-13: closed, no opening. Nothing raised.
- M-13 north along the stone wall to M-9 and up the east rim to L-3, by M-11, L-8, L-6, L-4: the wall is dark where people walk up to it and pale beyond. No opening. Raised: the square ends of the pale walls (N-8, M-14, N-14).

## Cleared up

- The rim leaves out the narrow spikes of the floor data. Most of them end on lines 4 yalms apart (y 498, 600, 806, 1011), and neither the texture nor the 3D view shows anything there, so they look like seams of that data. Smoothing them is right.
- The two drops listed beside walked floor (1352,438 and 1538,1316) are plants, not steps.
- The two loose ends lint lists lie outside the frame, at x 2048.
- The grass outside the clearing stays without floor colour: it is cut off by the wood and the wall, and as floor it would hide the shape of the clearing.

## Unsure

- Nobody has tried the rim in the game. That people are stopped at the first bamboo stems comes from the floor data only; stops.geojson is empty here.
- The data does not show how people come and go. If the portal is the way in, an editor may want to say so.
- How far out the bamboo goes is the decorator's choice; in the data it runs on, thinner, past the edge of the map.
''')
