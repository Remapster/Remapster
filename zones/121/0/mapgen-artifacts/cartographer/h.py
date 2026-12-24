import json
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='narrow-ways': x['text']="Ways narrower than about 8 px are drawn about 10 px wide, so that a strip of floor shows between their two wall lines; the walls there stand up to about 5 px outside the data. The strips past the crystal pits at (656, 1039) and (912, 1040) are widened the same way."
    if x['id']=='crystal-pits': x['text']="Four crystal pits are holes in the floor. Those at (912, 1264) and (1201, 1231) are small rings. Those at (656, 1039) and (912, 1040) are bays of the wall, joined to the bank they touch, so land colour shows where the pit is. The path runs on beside each; the roots over them are not drawn. The game map has a small circle at each. A crystal landmark would explain them."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F002","reply":"fixed","text":"The walls stand about 10 px apart, centre to centre, at all five spots. In the composed map at zoom 6 a strip of floor shows through each.","changed":["wall-t7ff3c","wall-ta93cb","wall-t51693","wall-t8845b","wall-tc7189","wall-t0f75c","wall-t2e82c","wall-t200d4","floor-1"]},
{"id":"F003","reply":"fixed","text":"Both pits are now bays of the wall, joined to the bank on the west and on the north-west; wall-1 and wall-2 are gone, the walls beside them run round the pits. The strip where the path runs is about 10 px wide, for which the opposite bank moved out by up to about 4 px. The rings at (912, 1264) and (1201, 1231) stay: floor shows beside both.","changed":["wall-1","wall-2","wall-tc7189","wall-t7ff3c","wall-t580d8","wall-t8845b","floor-1"]},
{"id":"F001","reply":"fixed","text":"ledge-1 moved 3 px east at (755, 647) and has a new point at (759, 655). The bank shows between the two lines in the composed map.","changed":["ledge-1"]}
],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("The four crystal pits and three free-standing trunks are holes with a wall round them.","Two crystal pits and three free-standing trunks are holes with a wall round them; the other two pits are bays of the wall.").replace("# Cartographer's report, 121/0, r0\n\nNo remarks and no findings were open.","""# Cartographer's report, 121/0, r1

## This round
- F002: the five narrow ways that looked shut are about 10 px wide now.
- F003: the pits at (656, 1039) and (912, 1040) are bays of the wall, with a clear strip for the path.
- F001: ledge-1 stands clear of the wall at (754, 652).
- The brief changed only by my own handoff notes.""")
open('out/report.md','w').write(r)
