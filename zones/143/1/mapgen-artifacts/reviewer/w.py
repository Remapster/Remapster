import json
d={"format":"remapster-review-delta/1",
"summary":"The ledge across the big hall is drawn as the remark hall-step-line asks: it starts on ledge-6, follows the edge in the height map and ends in the open at (985,872), so the hall no longer looks level. The exit and all three ways to the other maps can be reached. One blemish is left: ledge-6 stops about 11 px before its own drop ends.",
"remarks":{"cartographer:hall-step-line":"followed"},
"coverage":{
"F-6":"only the edge of the north-west cave touches it, clean",
"G-6":"cave spiral with its ledges and gaps for the climb, passage to map 2 fades out open; clean",
"I-6":"passage to map 2 runs north and fades out, open; clean",
"F-7":"round end chamber and its tunnel, walls join, clean",
"G-7":"ledge-7 starts on ledge-6 at (918,871) and follows the step; the gap to the north wall is open. ledge-6 ends too early at (930,853), raised",
"H-7":"ledge-7 tapers to its open end at (985,872), the slope east of it is free; the heap at (992,907) is closed on both sides",
"I-7":"cave spiral with its ledges and gaps, junction south of it open; the dirt heap at (1186,928) is walked round and needs no line",
"J-7":"the bend of the tunnel, both walls whole, clean",
"F-8":"exit tunnel fades out, arrow to North Gustaberg in the row of the game map, clean",
"G-8":"heaps at (928,972) and (968,992) closed on both sides, the way round is open, clean",
"H-8":"fifth heap at (972,1056) still closed on both sides, the other ways open, clean",
"I-8":"water between its banks, lift open to the east bank, Elevator readable and its leader ends on the lift",
"H-9":"the long bend of the tunnel, both walls whole, clean",
"I-9":"cliff line between the south hall and the water, side ways open, clean"},
"new":[{"role":"cartographer","cell":"G-7/d1","box":[928,850,944,857],"ids":["ledge-6"],"severity":"low","category":"missing",
"title":"ledge-6 stops 11 px before its drop ends",
"text":"ledge-6 ends at (930,853), but the same rock face goes on east to about (941,853). The height map has a sharp edge there, with about 4.1 to 4.4 yalm north of it and 2.9 south: a drop of 1.2 to 1.5 yalm from x 931 to x 940, about 1 yalm at x 941, and a slope from x 943 on (`./mgpy measure.py grid 926 849 948 859 --step 1`). In 3D it is a bare rock face (`./mg view 143 1 --at 937,872 --yaw 0 --pitch -15 --height 6`). W-05 asks for a line along such a drop. What right looks like: ledge-6 goes on from (930,853) over about (932,854) and (937,854) to (941,853) and ends there in the open. Its course west of (930,853), ledge-7 and the gap to the north wall stay as they are, as the remark hall-step-line asks. Nobody has tried this piece in the game."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 143/1, Palborough Mines, regeneration ticket #1805

The remark hall-step-line is followed. ledge-7 has the points of the remark, from ledge-6 at (918,871) to (985,872), and lies on the sharp edge of the height map. The high side is north, the shadow lies south, and the east end is open. `reach` finds the exit and all three ways to the other maps.

There is one new finding, low, for the cartographer: ledge-6 stops at (930,853), while its drop of 1.2 to 1.5 yalm goes on to about (941,853).

## Routes

- North Gustaberg to the passage in G-6: F-8, G-8, G-7, G-6. Open. In the big hall the ramp from the west tunnel passes north of ledge-6.
- North Gustaberg to the passage in I-6: F-8, G-8, G-7, H-7, I-7, J-7, I-7, I-6. Open.
- North Gustaberg to the lift: F-8, G-8, G-7, H-7, H-8, I-8. Open. The direct tunnels are closed by the heaps of rock, as the handoff heaps-closed says.
- The big hall, low side to high side: G-7, H-7. ledge-7 stops people, and the way up round its east end can be seen.
- The water hall to the south hall: I-8, I-9, and by H-8, H-9, I-9. Open on both sides.
- The end chamber in F-7 and the closed tunnel ends in G-8, H-7, H-8 and I-8: each ends in a rounded wall.

## What I am unsure of

- **ledge-6.** Nobody has tried the piece from x 930 to x 941 in the game. The height map and the 3D view both show a rock face.
- **The tone of the south hall.** As in the last report: it lies about 15 yalm over the water hall and has the same plain colour. The cliff line shows the drop, so I raise nothing.
- **The ledges in the two caves.** `stops.geojson` lists them as drops with no way back. I accept the handoffs nw-cave-no-arrow and ne-cave-no-arrow, as the gaps between the ledges lead up again. I did not measure them again.
- **What `finish` lists.** The 6 loose ends are ledges that end in the open. The 13 drops with no line are mostly the closed heaps and the dirt heap at (1186,928); I did not measure the smaller ones again.
""")
