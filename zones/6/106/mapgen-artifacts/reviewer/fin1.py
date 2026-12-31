import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="All three findings are fixed: the cave wall runs along the foot of the five rock blocks, the false way in near the mouth is closed, and the ice nobody reaches has pale lines all round. The way from the mouth to the ice is open and easy to read. Only a small pale patch on one shelf is new, a blemish for compose."
d['coverage']['H-12']="Lines unchanged and right; ledge-931's open end is where its shelf slopes down. The shelf has a paler tone than before, with a hard edge: raised for compose (low)."
d['new']=[{"role":"compose","cell":"H-12/a2","box":[955,1498,1002,1546],"ids":["tone.L0.b1"],"severity":"low","category":"design",
"title":"The small shelf behind ledge-931 has a height tone of its own",
"text":"The shelf between ledge-931 and wall-924 is now one height tone lighter than the floor beside it, and the patch stops in a hard straight edge at about y 1543, across floor that goes on. In the last review it had the tone of the floor. It is about 10 square yalms, and a patch under 40 has no tone of its own (H-04). Its heights, about 1 to 5 yalm, lie on both sides of the next step of tone, near 3.1 yalm. Right is the shelf in the tone of the floor round it, with the soft change of tone farther south running through as before. A much smaller sliver of the same kind lies along wall-td6fc9 near (886,1566). Also in: G-12."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"At all five blocks the cave wall runs along the foot, the ground behind is bare paper and no line is left over. They look like the other shelves of this map now."},
{"id":"F002","status":"fixed","why":"The line goes on along the foot of the block to (873,1620) and down to the mouth as one wall; there is no gap left."},
{"id":"F003","status":"fixed","why":"The northern piece is wall-951 and pale; it meets the crevasse and wall-940, and wall-910 starts there at full strength."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1 of 6/106, Bearclaw Pinnacle

The three findings of r0 are fixed. One new finding, low, for compose: a small shelf has a height tone of its own (H-12).

## Routes

- From the exit at the south mouth (G-13) to the ice chamber (I-5), by G-12, G-11, H-11, I-11, J-11, J-10, J-9, J-8, J-7, J-6 and I-6: walked again, as the walls changed. Open all along, and the blocks along the walls no longer look like rooms. Raised: the pale patch behind ledge-931 (H-12).
- From the ice chamber (I-5) to the crevasse (H-4 to F-3): stopped by the line across the ice, an unseen wall in the data. All lines of the strip behind it are pale now, so it reads as out of reach.
- Back from the ice chamber to the exit: the arrow and the name at the mouth make the way out clear.

## Looked at and not raised

- The open ends of ledge-931 and ledge-936, which lint lists: both shelves slope down to the floor there.
- The crevasse is black in the 3D view, so a pit in brown is right. It needs no red arrow.
- The lighter floor in the south is a height tone, as the cave climbs.
- The two drops of 0.8 yalm that the drops check lists, at (964,438) and (1066,484), lie on the ice shelves left out beside the crevasse. The one near (1194,604) lies behind the drawn wall.

## Unsure

- Where the map should end. The exit line z068 crosses the cave at x 1057 (H-11), so players most likely never see the stretch from there to the mouth. The cartographer has asked the editor. If the map ends there, the exit label moves with it, and the pale patch goes too.
- The unseen wall across the ice is known from the data only, and its last 23 px are the cartographer's. Nobody has tried it in the game.
- That nobody gets onto the five blocks was judged by heights and 3D views, against the floor data, which calls them reached on foot. A try in the game would settle it.
""")
