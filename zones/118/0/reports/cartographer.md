# Buburimu Peninsula (118/0), round r0

A run for a regeneration ticket. No finding was open; six remarks were new. All six are drawn.

## The remarks
I compared each bank with the height map first: the break in the ground runs along the points the remarks give.
- bank-j7-whole: `wall-6` is now the whole bank, (1222, 813) to (1222, 915). `wall-7` and `wall-8` are gone.
- bank-j8-whole: `ledge-t0541c` is the whole bank, (1222, 973) to (1287, 1075). `wall-9`, `ledge-td6f0b` and `ledge-t2136c` are gone.
- bank-h8-whole: `ledge-tf4a77` is the whole bank, (1037, 967) to (1063, 941). `wall-12` is gone.
- bank-e9-whole: `ledge-t7b5a6` is the whole bank, (647, 1138) to (722, 1095). `ledge-t83849` is gone.
- bank-f6-whole: `wall-10` runs from wall to wall. `wall-11` is gone. The way round the north of the mountain is open, and the exit to the Maze of Shakrami is reachable by it.
- headland-closed: `wall-64` goes from (901, 1110) to the small rock `wall-57`, which I took to be rock.10, and `wall-65` from the rock to (924, 1136). The rock's own outline closes the space between them. `wall-t75e73` is split at (901, 1110); its west part `wall-t75e73.1`, `wall-t0a180` and `wall-t47443` are paler. The beach cliffs, the covered ways and the floor are as they were.

The points are those of the remarks, but for the two at the rock: `wall-64` runs 2 px on to the rock's corner (915, 1121), and `wall-65` starts at its corner (917, 1128), not at (918, 1128).

## Earlier findings
- F003 is untouched.
- F004 and F005: the remarks replace their rule at these banks. The handoff `short-banks` is out; `long-banks` takes its place.

## Checks
- All five exits are reachable. The loose ends `lint` names are the open ends of the banks and of the beach cliffs, on purpose. The islands `reach` names are the outer lands, the rocks and the outpost.
- `finish` lists 78 drops beside walked floor with no line, each about 3 yalm long or less in the part of the list I read (the 40 tallest). I took them for rocks and bits of cliff foot and did not look at each. On the height map I saw no other long bank without a line.

## Unsure
- Six short seams in the height map have no line: near (716, 947), (940, 915), (1068, 915), (1229, 940), (1068, 1043) and (1004, 968). Each is about 10 px long. The ground differs by roughly 1 to 2 yalm across them, close to what people can walk up. No remark names them and `stops.geojson` has nothing there. An editor who knows the place could say whether they are steps.
- The thin arch `ledge-14` ends a few px from the north end of the bank in J-8. They do not touch, but it is tight. I left the arch as it was.
- `svgq.py reach` does not show the headland as cut off, as it lets the covered ways below join it. I judged the closing by the shared end points and the preview.
- From the last run, still open: the coast ends at about (1286, 522) and (609, 1356), as on the game map, and the floor past the exits to Bibiki Bay and the Labyrinth of Onzozo hardly shows.
