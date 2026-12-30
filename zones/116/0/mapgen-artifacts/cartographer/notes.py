import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='towers-rooms':
        e['text']=e['text'].replace(' Stairs go in the room',' The two sides of each stairway are dashed lines of their own (wall-101 to wall-106, F006), because compose adds none there. Stairs go in the room')
h.append({"id":"west-way-short","for":["decorator","reviewer"],"text":"The northern way to West Sarutabaruta (floor-1) ends at x 667, open from (667,531) to (667,550), as the remark west-way-open-end asks. It is 17 px long, so shorter than the usual 32 px on purpose. compose draws no sides beside so short a way, so wall-10 and wall-11 run on along it to its end; their two free ends there are the open mouth, not a gap to close.","applies_to":{"box":[645,512,690,558]}})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F006","reply":"fixed","text":"floor-16, floor-21 and floor-26 carry data-covered=\"yes\". The mark alone changed nothing in the preview: compose drew no sides there, also when I tried the ways at 32 px. So I drew the two sides of each stairway myself as dashed lines of a covered way (rm-s-trail), 6 px apart, along the edges of the stairs in the texture. Two dashes show on each side and the floor stays clear between them, so the width is enough. They end with the stairs and do not fade.","changed":["floor-16","floor-21","floor-26","wall-101","wall-102","wall-103","wall-104","wall-105","wall-106"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
new='''# East Sarutabaruta, 116/0, run of 2026-12-30, round r0

## This round
- west-way-open-end: done. floor-1 ends at x 667, open from (667,531) to (667,550); only its points west of there are gone. After the cut compose drew no sides beside the short way, so I let wall-10 and wall-11 run on along it to its end.
- F006: fixed. The three stairways past the towers have the covered mark and two dashed sides each, 6 px apart (wall-101 to wall-106). The mark alone gave no sides in the preview, so the lines are drawn by hand.
- The ticket's names with a map number are the decorator's work. No wall was moved for them.
- Nothing else in the drawing changed.

## Unsure in this round
- The west way and the stairway sides do not fade out as at the longer exits: the west way's walls taper, the dashes just stop. A slight step in the floor's tone shows at x 684, where the way begins. Both come from compose.
- The brief speaks of the trims `field` and `stairs`, but my folder has `L0` and `L1`, and no `walls.svg`. I used L0 for the stairs, which shows them. I could not compare with the traced lines.
- `svgq finish` lists 13 loose ends: the 11 from before and the two sides of the open west way. The 41 places it calls cut off are the same as before. It lists 140 short drops with no line, the tallest 2.9 yalms; I did not look at each.

# From the run of 2026-12-27

'''
r=r.replace('# East Sarutabaruta, 116/0, run of 2026-12-27, round r0\n\n','',1).replace('## This round','## Round r0',1).replace('## Unsure in this round','## Unsure in that round',1)
open('out/report.md','w').write(new+r)
