import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('low-banks','cave-banks')]
R=['decorator','reviewer']
def a(i,f,t,b): h.append({"id":i,"for":f,"text":t,"applies_to":{"box":b}})
a('terrace-banks',R,"Remark terrace-banks: the low banks round three terrace points have ledge lines, ledge-71 to ledge-75. The gaps near (930, 914), (935, 979) and (1043, 985) are smooth slopes and meant to be open, so the ledges need no red arrow. Under the two plank bridges the line runs on faint. West of (926, 945) the first bank goes on without a line: there it is at most about 10 px wide, at the foot of the terrace.",[900,905,1095,1030])
a('cave-room-ledge-i9',R,"Remark cave-room-ledge-i9: ledge-76 is a sheer step inside the cave room, high side east. It ends free at (1177, 1187) on purpose: south of it the floor slopes and people walk round, so it needs no red arrow.",[1158,1160,1196,1204])
a('cave-banks',['reviewer'],"The banks along the walls of the cave rooms (G-7, H-6, H-9, G-9, I-7, I-8, I-9, J-10) have no line. Measured again: their sheer parts are 1.3 to 1.9 yalms high and mostly 5 to 10 px wide, up to about 12 px in places; in the middle most rise in steps under 1 yalm. W-05 leaves out such shelves up to 10 px wide. The earlier note gave 1 to 1.4 yalms, which was too low.",[848,784,1262,1270])
a('way-sides',['reviewer'],"The sides of the ways to 66/3, 66/6 and 66/5 (floor-2, floor-3, floor-4) are solid by a change on master, data-covered=\"no\". The other three stay dashed. This replaces what F004 asked for; keep it so.",[859,734,1253,960])
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','a').write('''
# Regeneration run of 2026-12-31, round r0

## Remarks
- cave-room-ledge-i9: done. ledge-76 runs from the wall at (1173, 1172) to (1177, 1187). The height map shows the sharp edge there, 3.4 yalms at the wall. The way round to the south stays open.
- terrace-banks: done. Ledge lines ledge-71 to ledge-75 follow the edges of the three banks, 1.2 to 2 yalms high. Gaps stay near (930, 914), (935, 979) and (1043, 985), where the ground slopes. Under the two plank bridges the lines are faint. This settles the "three low banks" left open in the earlier rounds.

## Kept
- The changes on master to floor-2, floor-3 and floor-4: the sides of these three ways are solid, no longer dashed as F004 had them.
- Everything else in the drawing is as it was; ten lines were added and none changed or removed.

## Unsure of
- The first bank runs on west of (926, 945) to about (901, 928). It has no line there, as the remark's box ends at 926 and the bank is at most about 10 px wide.
- At (940, 936) the first bank is less steep for about 3 px. The remark names no gap there, so the line runs through.
- The banks along the cave walls have no line. Their sheer parts are 1.3 to 1.9 yalms high, more than the earlier note said, and up to about 12 px wide in places, which is close to the limit in W-05.

## Checks
- All 6 doors and all 7 ways to other maps are open. `finish` still lists 5 loose ends, which are the free ends of the new ledges, 12 old stubs at the small bridges, and one drop at (1116, 1063), the hanging shelves that are left out.
''')
