import json
H=[
("trim-ids-changed",["reviewer","cartographer"],"The trim came from the original (109/0), where the backdrop hill southeast of Hexmarsh is 0:471 and 0:472. In this zone those ids are two ground tiles with walkable floor, at H-5 and I-11 (box 264,152 to 272,160 and 272,336 to 280,344). The hill here is 0:512 and 0:513. The trim now names those, so the two tiles show again.",{"box":[304,350,341,372]}),
("hill-left-out",["cartographer","reviewer"],"The backdrop hill southeast of Hexmarsh is dropped and is no floor: the game map does not draw it. walkable.geojson and the floor picture still hold it as a slanted strip of its own. Draw no floor and no wall for it.",{"box":[308,350,341,372]}),
("p2-is-no-bridge",["cartographer","reviewer"],"Piece P2 of the brief, the only floor of level 1, is not a bridge. It is the corner of a bank tile (0:8091) lying over the foot of the dropped hill. It needs no bar on floor-L1 and no line on walls-hidden.",{"box":[308,363,312,368]}),
("trees-dropped",["cartographer","decorator","reviewer"],"Three kinds of broad-crowned tree and bush (_or_w42_h, _or_w43_h, _or_w48_h) are dropped on the whole map, because their crowns hid 3 % of the floor. The game map draws no trees. Other plants still show as dark dots, most on the banks and some past the terrain edge: they are no walls. The pictures therefore do not show where all trees stand.",{"box":[120,115,395,395]}),
("gates-stay",["cartographer","reviewer"],"Four gates stay in the picture, each a wall across the way with an opening at its door: a stone one at K-4 (356,137), and three of brown spiked timber or hide at F-11 (212,351), I-11 (268,358) and L-11 (364,335). Each passage shows as floor through or beside the gate; only strips under the gate structure are hidden. The game map draws none of the four.",{"box":[205,133,370,362]}),
("towers",["cartographer","decorator"],"The round brown shapes about 2 map units wide, most on the bank tops, are towers (_home_h). The thin posts near them are tall chimney-like towers (_home_entotu_h). The larger round shape at K-6 (345,186) is a broad tower with a roof (tr_kud), standing on open floor with short spiked fences round it. No way inside shows from outside.",{"box":[342,180,354,190]}),
("ways-not-on-game-map",["cartographer","reviewer"],"The game map does not draw three parts that the data has as reached floor: the area in the north round H-4 with its way in from G-5, the way south from F-11 to the exit z2i0, and the way south from I-11 to the exit z2i2. All three show in the trim.",{"box":[200,118,298,386]}),
("closed-exit-e12",["cartographer","reviewer"],"The exit at the southwest end, E-12, is gone, but the way itself is still there: ground runs on to the terrain edge at 148,392. Spiked fences (saku) stand in it near 156,375. From above and in 3D they look like short pieces with gaps, not a closed barrier, and the floor data goes on past them. So the way is walked to its end and closed there.",{"box":[144,368,160,393]}),
("tile-step-hexmarsh",["cartographer"],"The straight wall line at x 280, y 352 to 368, west of Hexmarsh, and its short bend at the top follow a seam between two terrain tiles set at different heights (about 2 yalms at 280,360). It lies on the bank top and is no natural edge.",{"box":[278,350,286,369]}),
]
json.dump([{"id":i,"for":f,"text":t,"applies_to":a} for i,f,t,a in H],open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Surveyor's report, 90/0 Pashhow Marshlands [S], r0

One trim, `marsh`: the open marsh. It has no rooms and no real floor over other floor. The cover passes: 99.7 % visible (97.0 % with the trim as it came).

## What changed against the original's trim

1. **The hill's ids.** The trim removed 0:471 and 0:472, the backdrop hill southeast of Hexmarsh in the original. In this zone those ids are two ground tiles people walk on, at H-5 and I-11, so the map had two square holes and the hill stayed. The hill here is 0:512 and 0:513 (same names, or_fld_3_m and or_fld_2_m). Both operations now name these, and the bank tile that stays is 0:8091.
2. **Trees.** Three kinds of broad-crowned tree and bush are dropped: `_or_w42_h`, `_or_w43_h`, `_or_w48_h`. They stood for most of the hidden floor. The game map draws no trees.

Gates, towers and fences stay.

## Floor no picture shows

Only the hill, 241 square map units, marked as not floor. The data says players reach it. It is a piece of its own, beyond the terrain edge.

## Wall lines

Previewed with the default settings: 542 lines, none crossing. No tracing setting is changed. One straight line west of Hexmarsh is a terrain seam (handoff `tile-step-hexmarsh`).

## Remarks and findings

None in this round.

## Unsure

- E-12: whether the fences close the way in the game. The data and the pictures say one can pass.
- H-4: the northern area is reached floor in the data, but the game map leaves it out. A door (`_2i4`, 249.5,164.5) stands in its way in; the 3D view does not show it, and I cannot tell when it opens.
- Whether the hill's foot can really be reached, as the data says.
""")
