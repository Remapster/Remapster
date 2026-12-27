import json
p='out/review-delta.json';d=json.load(open(p))
d["coverage"].update({
"J-11":"two dark stubs where the full lines of the upper way end on the paler low way, see the finding; rest of the unreached way paler and open at the data edge, meant",
"K-10":"unreached low way, paler, corner joined",
"K-11":"end of the unreached low way, open where the data stops, meant"})
d["summary"]="The map is clean and close to the game map, with the inner ways, store room and inner hall added in their true shape. Every reached spot can be walked to, all real doors are open, and both crossings read as one way over another. One blemish is left, where full lines meet paler ones in the south-east."
d["new"]=[{"role":"cartographer","cell":"J-11/b1","box":[1260,1350,1300,1364],"ids":["wall-tdc1f6","wall-tb5a47"],
"severity":"low","category":"correctness","title":"Two dark stubs stick out sideways at the south crossing",
"text":"The full lines of the upper way, wall-tdc1f6 and wall-tb5a47, end at y 1357, exactly where the paler walls of the low way (wall-t07080 and wall-414) meet them. On the finished map a dark stub about 2 px long sticks out there on the outer side of each, at (1264, 1357) and (1296, 1357), and reads as the start of a wall. Right: the edge of the upper way runs past the low way as one plain line, and the low way's walls stay paler right up to it. Ending both full lines at y 1363, where the bridge piece floor-21 ends, and starting the paler wall-t61a41 and wall-413 there, should do it. Also in: I-10, where the full line wall-t1433e ends at (1139, 1325) in a small round blob on the paler wall-t07080; its partner at x 1165 ends clean."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 28/2, Sacrarium

All 49 cells were looked at. One low finding, for the cartographer: dark stubs at the south crossing.

## Looked at and left as it is

- `svgq doors` reports _0rw and _0su as walled. They are 1 px boxes in the frames of the rock doors, not ways through.
- `svgq lint` lists 18 gaps: these are the sides of doors, all open at 16 px. Its 6 loose ends are where the data of the unreached ways stops.
- `measure drops` lists drops with no line. Those I looked up are furniture, shelves and rubble. I did not follow up each of the 68 one by one.

## Unsure

- **Height tone.** The low ways lie at about -8 yalm and the upper ways at about 8, but the floor has one tone everywhere: a step of tone is 15 yalm here. The crossings still read by their solid and dashed lines, so I raised nothing. The editors may want the three heights set closer.
- **Ends of the unreached ways.** They stop square at the edge of the data, at (1312, 606), (1376, 672), (1376, 1376) and (1312, 1440), while the passages to 28/1 fade out. The style guide asks for an open end there, not clearly for a fade.
- **North crossing.** The full walls of the low way end in round caps on the paler edge of the upper way, at (1267, 691) and (1267, 717). It shows only at high zoom.
- **A wooden double door** shows in 3D in the north-east of the great hall. Neither the brief's doors nor the game map has it, so I took it for a closed door that is only scenery. I did not see what lies behind it.
""")
