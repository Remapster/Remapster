import json
ids=['tree.hill-i8-west','tree.hill-i8-east','tree.hill-h9-north','tree.hill-h9-south']
json.dump([{"id":"F002","reply":"fixed","text":"Four single canopy trees added, in the size of the wood's trees: on the hill in I-8 with their feet at (1124,1031) and (1147,1019), on the middle hill's south-west part at (1045,1123) and (1059,1146). Each keeps about 3 px or more from every wall line, and none reaches a way. The wood's own trees have not moved.","changed":ids}],open('out/replies.json','w'),indent=2)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='wood-past-data':
        e['text']=e['text'].replace('which leaves few on the narrow hilltops.','which leaves few on the narrow hilltops; four single trees (tree.hill-*) fill the barest two hills (ticket-2026-12-31, F002).')
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Yorcia Weald [U], map 264/7, round r0

- ticket-2026-12-31 and F002: done. Four single trees added on the hills between the ways: two in I-8, at (1124,1031) and (1147,1019), and two on the south-west part of the middle hill in H-9, at (1045,1123) and (1059,1146). They have the size of the wood's trees and touch no wall; the ways stay clear.
- Nothing else changed. The wood (`wood.weald`) fills as before, and there are still no labels, water, stairs or buildings, as the game map shows none.
- The hilltops stay bare paper, not floor, until somebody has tried in the game whether people can climb them (F001).

Unsure of:

- The hills are still thinner than on the game map: more trees of this size would touch the walls or crowd the ones there. The places follow the room between the walls, as the game map is too faint to show single trees.
- If F001 finds that people can walk on the hilltops, the trees there have to be looked at again.
- The game map may sit off the data, so the outer edge of the wood is approximate.
- The hollow trunk over the way at (1078, 988) is not drawn, as the game map does not show it. Players do walk through it, so the editors may want it as a landmark.
''')
