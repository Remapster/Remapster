import json
json.dump([
{"id":"F001","reply":"fixed","text":"The top is one pale line now: wall-7 goes on by (1121, 1101), (1137, 1108) and (1140, 1117) and takes in wall-8, whose id is gone. The new wall-41 is the foot. It leaves wall-21 at (1104, 1108), not at the corner of wall-4: up to there the foot and the edge of the pocket are the same line. It ends on wall-21 at (1131, 1138). No floor between them.","changed":["wall-7","wall-8","wall-41"]},
{"id":"F002","reply":"fixed","text":"The top (now part of wall-7) goes on by (1486, 948), (1504, 941) and (1516, 931) and north, and tapers out at (1516, 889). It runs at x 1516, not 1512, to follow the same height, 12 yalm, as the rest of the line. The new wall-42 is the foot: from wall-23 at (1497, 974) by (1500, 957) back to wall-23 at (1521, 951).","changed":["wall-7","wall-8","wall-42"]},
{"id":"F003","reply":"fixed","text":"The new wall-43 is a closed pale wall round the foot of the knoll, as wall-11 is. The decorator can take out knoll-g9; the handoff says so.","changed":["wall-43"]},
{"id":"F004","reply":"fixed","text":"The two pieces share one line now: wall-16 is open and starts and ends on wall-15, at (1359, 1256) and (1360, 1241).","changed":["wall-16"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='knoll-in-walls']+[{"id":"knoll-in-walls","for":["decorator","reviewer"],"text":"The knoll at G-9 is a wall of the drawing now, wall-43 (F003). Take knoll-g9 out of the decor, or it shows twice.","applies_to":{"box":[928,1119,961,1152]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read().split('\n## Round r1')[0].rstrip()
r+='''

## Round r1
- F001: the cliff at I-9 has its top (wall-7, which now takes in wall-8) and its foot (wall-41).
- F002: the top of the cliff goes on north at L-8 and L-7; its foot is wall-42.
- F003: the knoll at G-9 is a pale closed wall, wall-43. The decorator has to take out knoll-g9.
- F004: the two land pieces at K-10 share one line where they touch.
- brief.md only passes on my own handoff from r0; nothing to change for it.
'''
open('out/report.md','w').write(r)
