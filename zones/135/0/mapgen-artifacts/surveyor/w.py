import json
H=[
{"id":"castle-gate-behind","for":["cartographer","decorator","reviewer"],"text":"Table 2 and 3. The portcullis (zva_mon01_m) shuts the castle gate: the floor people reach ends at x 131 (px 524), y about 234.8 to 237.2. Everything west of it in the box, the hall inside the castle (x 116 to 131), is behind the closing: leave out its floor, walls and dashes, and close the wall at the gate (E-11). The field trim still shows the hall bare, because the cut over the gate was kept as it was; its traced lines there are not for the map. This replaces the older remark castle-gate, which kept the hall.","applies_to":{"box":[115,233,131,239]}},
{"id":"tunnel-end","for":["cartographer","reviewer"],"text":"Table 4. The former way to Uleguerand Range can still be walked to x 197 (px 788) and ends there at rock. Nothing lies behind it in the data. The piece people walk stays as a covered way, and a wall stands at its end (E-11).","applies_to":{"box":[186.5,210.5,197.5,213.8]}},
{"id":"road-behind-rocks","for":["cartographer","decorator","reviewer"],"text":"Table 1 and 5. New rocks (bougyo_rock01_m, bougyo_rock03_m, zal_w02b_h) fill the road: the floor people reach ends at about x 331 (px 1325). The road behind them, x 331 to 360, is in the data, in the field trim and partly on the game map, but nobody reaches it here: leave out its floor and paler lines, and close the wall at the rocks (E-11). This replaces the older remark road-blocked, which kept the road with paler lines.","applies_to":{"box":[331,288,361,303]}},
{"id":"rock-over-tunnels","for":["reviewer"],"text":"The cuts take the rock and snow off the tunnels. Two strips of high ground nobody reaches go with it (px 867,1324 and 1328,761): each is the top of the rock over a tunnel, no bridge. The third place in the cover's list (px 554,996) is the bottom of the south end of the chasm before the castle, some 35 yalms down under overhanging rock, reached by nobody. None needs a trim."}
]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump(json.load(open('out/handoff.json')),open('/dev/null','w'))
open('out/report.md','w').write('''# Surveyor's report, Dynamis - Xarcabard (135/0), r0

**The trim is unchanged.** One trim, `field`, shows all floor of the map; it is all one level. The cover passes: 99.3% of the target and of all reached floor.

## The ticket (#350)

It asks for work in the drawing and the labels. I looked at each closing in the trim and in 3D, and read from the walkable floor where people have to stop:

| closing | floor ends at | behind it |
|---|---|---|
| castle gate, D-7: portcullis | px x 524 | the hall inside the castle: leave out |
| tunnel to Uleguerand Range, F-7: rock | px x 788 | nothing in the data; the piece before it stays |
| east road, J-9 to K-9: new rocks | px x 1325 | the road on to px x 1440: leave out |

`handoff.json` tells the cartographer and the decorator so. It replaces the older remarks `castle-gate` and `road-blocked`, which kept the land behind.

The trim still shows the hall and the road behind the closings. I left that: they do not count in the cover, no floor people walk is hidden, and a changed trim would move the ground under a map that is otherwise finished.

## Remarks and findings

None open.

## Unsure

- The cut over the castle gate (box 115 to 133.5) now uncovers a hall that is left out. It could be made shorter, to the gate only. That would change the picture and the traced lines at the gate, for no gain on the map.
- The rocks on the east road are uneven, so the line of the closing between px x 1325 and 1338 is for the cartographer to choose.
''')
