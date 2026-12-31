import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='rocks-drawn':
        e['text']="The game map draws rings at (907,1275) and (1267,1211): rocks here. The third rock, at (1155,960), is only in the data, the same kind of hump. The ring at (850,1206) is the cartographer's closed outline (wall-20), so it has no rock."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
p='out/report.md';s=open(p).read()
s=s.replace('round r0 of the regeneration run','rounds r0 and r1 of the regeneration run').replace('for the decorator.\n\n## This round\n','''for the decorator in either round.

## Round r1
- The cartographer drew four rock bulges at the valley rims, a closed hump at (851,1206) and two ledges by the west plank bridge.
- The new rim at (1101,1302) ran into a tree. That tree and two beside it, tree-4 to tree-6, moved by 12 to 33 px, so that all are clear of the walls and stand loosely.
- The rock at (907,1275) has a new rim close by and stays: it is clear of the line and on its hump.
- The river still lies on the drawing's lines. The way down to the west plank bridge is walked both ways (bridge-way-down), so it has no red arrow.

## Round r0
''',1)
open(p,'w').write(s)
