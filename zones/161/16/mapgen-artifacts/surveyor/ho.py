import json
C=["cartographer","reviewer"]
def h(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
all_=[229,229,267,267]
H=[
h("walls-by-hand",C,"The traced wall lines hold almost nothing here (4 lines, 33 px), and no tracing setting helped. Draw the edges from the heightmap and the game map. Positions in px, read from the height picture to about 2 px. Outer wall: square (918,918) to (1066,1066), closed all round. The cross of sunken ways (floor -23) lies between four quarters (floor -19); its edges are drops of 4 yalm: x 980 and x 1004 for the north and south ways, y 980 and y 1004 for the west and east ways, slightly uneven rock.",all_),
h("ramps",C,"Four ramps climb from the sunken ways (-23) to a landing at quarter height (-19) at the outer wall. Each fills one half of its way; the other half stays low as far as the outer wall, with a drop between them. In px: north, x 992 to 1004, climbing north from y 941 to 928, landing open to the north-east quarter; east, y 992 to 1004, climbing east from x 1044 to 1056, landing open to the south-east quarter; south, x 980 to 992, climbing south from y 1044 to 1056, landing open to the south-west quarter; west, y 980 to 992, climbing west from x 941 to 929, landing open to the north-west quarter. The drop between ramp and low half: north x 992, y 918 to 941; east y 992, x 1044 to 1066; south x 992, y 1044 to 1066; west y 992, x 918 to 941. No wall line across the landings' open side. The game map shows the same.",all_),
h("centre-ribs",C,"Four rock ribs about 4.5 yalm high run diagonally from the quarters' inner corners, px (980,980), (1004,980), (980,1004), (1004,1004), to a rock knob at (992,992), about 6 px across. They part the four sunken ways from each other; the game map draws them as an X. The data counts their tops as floor, but they are walls.",[244.5,244.5,251.5,251.5]),
h("no-upper-level",C,"There is no bridge or upper level on this map. The level 1 and 2 pieces in the brief, P7 and P57 among them, are rock: bulges on the outer walls at about -15 (marked notfloor in the trim) and the raised rims of the quarters and ribs at about -18. Do not draw P7 as a bar across the floor, and draw no walls-hidden for them.",all_),
h("teleporter-pads",["cartographer","decorator","reviewer"],"The star shapes, one in each quarter, are the teleporter pads: about 1 yalm high with three claws, middles near px (947,947), (1037,947), (947,1037), (1037,1037). The floor runs on under them.",all_),
h("cut-columns",C,"The trim removes the ceiling and the upper parts of the rock columns and claws. The small hollow squares on the quarters, about 2 px wide, are the feet of thin columns from floor to ceiling, and the specks at px (960,960), (1024,960), (960,1024), (1024,1024) are stumps of the same kind. The game map draws none of them.",all_),
h("no-exit",C,"The data lists no exit or passage, and the outer wall has no opening: people come and go by the teleporters. Leave the outer wall closed.",all_)]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Surveyor's report, map 161/16 (Castle Zvahl Baileys), r0

## The trim
One trim, `main`. The map is one square rock hall: four raised quarters (-19), a cross of sunken ways (-23), four ramps and a teleporter pad in each quarter. No floor people walk on lies over other floor, so one trim is enough.

- `cut` 3 yalm over the floor: the ceiling at -6 and the upper parts of columns and walls.
- `notfloor` from -15.6 up: bulges of the rock walls and columns that the data counts as floor, 4 yalm and more over the quarters.

Cover: passed, 99.6 % visible. Before the `notfloor` it passed too, at 99.1 %; the operation is there because the bulges are no floor, not to pass. "Floor no picture shows" lists nothing.

## Remarks and findings
None in this round.

## Unsure of
- **Wall lines.** The preview has only 4 short lines (33 px). I tried cut heights from 1 to 8 yalm and nine tracing settings, some of them together. The best, `city_shortest_line_yalm` 2, gave 34 lines, mostly column feet and pad claws and only scraps of the real edges, so I kept the defaults. I do not know why the tracer misses them. The cartographer must draw them by hand (handoff `walls-by-hand`, `ramps`, `centre-ribs`).
- **The positions in the handoff** are read from the height picture, to about 2 px.
- **The rims of the quarters and the ribs** (about -18) still count as floor in the trim. I left them, since they join the quarters' floor without a clear edge.
- **The hall is very small on the sheet**, about 148 px of 2048, as on the game map.
""")
