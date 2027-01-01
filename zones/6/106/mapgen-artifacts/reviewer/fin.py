import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="A clear map of one winding cave: the way from the mouth to the ice is open all along, its walls are closed, and the crevasse reads as a pit. Five rock blocks along the walls are drawn as floor, though nobody can get up on them, and one of them has a gap in its line. The rest is clean."
d['coverage'].update({
"J-7":"Way open. The block behind ledge-935 is drawn as floor, but its sides are sheer: raised.",
"J-8":"Way open, walls follow the rock. The block behind ledge-934 is drawn as floor: raised with J-7.",
"J-9":"The bump in the west wall and the bay in the east wall are in the heights too. Way open. Top end of the block behind ledge-933: raised with J-7.",
"J-10":"Way open, walls at the foot of the rock. The block behind ledge-933 is drawn as floor: raised with J-7.",
"I-12":"South wall closed. The block behind ledge-932 is drawn as floor: raised with J-7.",
"H-5":"wall-940 meets wall-910. The short piece of wall-910 behind it is not pale: raised (low).",
"H-12":"Inner side of the bend closed. The shelf behind ledge-931 slopes down to the floor at its south end, so its open end near wall-924 (lint's gap) and its floor are right.",
"G-12":"Way open. ledge-td6fc9 stops short of the wall and the block behind it is floor: both raised. The lighter floor in the south is the next height tone up (H-02), as the cave climbs.",
"G-13":"Mouth open, short way on fades out, arrow starts at its end, name clear of lines and grid. South end of ledge-td6fc9: raised."})
d['new']=[
{"role":"cartographer","cell":"J-7/c2","box":[1272,848,1295,918],
 "ids":["floor-1","ledge-935","ledge-934","ledge-933","ledge-932","ledge-td6fc9"],
 "severity":"medium","category":"wrong","title":"Five rock blocks nobody can get onto are drawn as floor",
 "text":"The ground behind ledge-935, ledge-934, ledge-933, ledge-932 and ledge-td6fc9 has the floor colour, so it looks like small closed rooms in the cave wall. In 3D they are blocks of rock with sheer sides, also at their ends (seen for 935, 933, 932 and td6fc9). The heights agree for all five: they stand about 1.3 to 2.4 yalm over the floor, and even the easiest way up measures about 70 degrees, for example -18.8 to -16.6 yalm within about 0.7 yalm at (1285,853). The handoff shelf-ledges keeps them as floor because the floor data joins them at their ends, but that data fills narrow steep strips in (W-05), and that is what it does here. Right is bare paper inside (F-05), as this map already has it for the same kind of shelf at (1245,1135) and (1240,710): let the cave wall run along these five lines, take the ground behind them out of floor-1, and leave out the pieces of cave wall behind them, so that all such ground looks the same. ledge-931 and ledge-936 stay as they are: their shelves slope down to the floor at one end. Also in: J-8, J-9, J-10, I-12, G-12, G-13."},
{"role":"cartographer","cell":"G-13/b1","box":[873,1600,890,1622],"ids":["ledge-td6fc9","wall-913"],
 "severity":"medium","category":"correctness","title":"ledge-td6fc9 stops short of the wall, as if there were a way up",
 "text":"The line ends in a point at (886,1608), 15 px from wall-913, so it looks as if people could walk in behind it from the south. The drop goes on to the wall without a slope: 6.7 to 5.1 yalm between (881,1609) and (882,1611), and 7.0 to 5.6 yalm between (876,1615) and (876,1619). The 3D view shows the same sheer face there. Right is a line that runs on along the foot of the block, through about (882,1612), and ends on wall-913 near (873,1620). Also in: G-12."},
{"role":"cartographer","cell":"H-5/d2","box":[1064,602,1067,626],"ids":["wall-910"],
 "severity":"low","category":"design","title":"wall-910 is not pale behind the unseen wall",
 "text":"The ice behind wall-940 is ground nobody reaches, and wall-950 is pale for it, but the first piece of wall-910, from (1067,602) to (1066,626), borders the same ice at full strength. F-03 asks for half opacity on all lines of such a part. Right is wall-910 split at (1066,626), where wall-940 meets it, with data-unreached=\"1\" on the northern piece only. The rim of the crevasse can stay as it is."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 6/106, Bearclaw Pinnacle

Three findings, all for the cartographer: two medium, one low.

## Routes

- From the exit at the south mouth (G-13) to the ice chamber (I-5), by G-12, G-11, H-11, I-11, J-11, J-10, J-9, J-8, J-7, J-6 and I-6: open all along, at no point narrowed by a line. Raised: the closed blocks along the walls look like rooms (J-7, J-8, J-10, I-12, G-12), and ledge-td6fc9 seems to have a way in behind it (G-13).
- From the ice chamber (I-5) to the crevasse (H-4 to F-3): stopped by the line across the ice, which is an unseen wall in the data. The pale strip and the brown pit behind it read as out of reach. Raised: one short piece of wall there is not pale (H-5).
- Back from the ice chamber to the exit: the arrow and the name at the mouth make the way out clear.

## Looked at and not raised

- The open ends of ledge-931 and ledge-936, which lint lists: both shelves slope down to the floor there.
- The crevasse is black in the 3D view, so a pit in brown is right. It needs no red arrow.
- The lighter floor in the south is a height tone, not a patch.
- The two drops of 0.8 yalm that the drops check lists, at (964,438) and (1066,484), lie on the ice shelves left out beside the crevasse. The one near (1194,604) lies behind the drawn wall.

## Unsure

- Where the map should end. The exit line z068 crosses the cave at x 1057 (H-11), so players most likely never see the stretch from there to the mouth. The label at the mouth fits the map as drawn. The cartographer has asked the editor; I raised nothing.
- The unseen wall across the ice is known from the data only, and its last 23 px are the cartographer's. Nobody has tried it in the game.
- Whether a player can get onto the five blocks was judged by heights and 3D views, against the floor data, which calls them reached on foot. For the block behind ledge-934 I had heights only, no 3D view. A try in the game would settle it.
""")
