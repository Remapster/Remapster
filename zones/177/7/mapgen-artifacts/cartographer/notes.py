import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='cells-are-floor': e['text']=e['text'].split(' Their crossed')[0]+' Each cell is a straight-edged cross, as on the other maps of the zone; the game map draws them round.'
    if e['id']=='passage-short':
        e['text']="The way to map 177/1 begins to fade inside the stairs, at y 812, 21 px before the edge of the data at y 833, and ends at y 844, as the north-east chamber lies just south of it, 16 yalms lower. The two do not meet: the chamber's wall is closed on purpose. The fading walls are marked as not covered, so they are solid: it is the same stairway as before."
        e['applies_to']={'box':[1130,808,1174,852]}
    if e['id']=='left-out': e['text']=e['text'].replace("inner bends.","inner bends and beside its last steps.")
json.dump(h,open(p,'w'),indent=1)
cells=[f'wall-{k}' for k in range(26,34)]
json.dump([
 {"id":"F002","reply":"fixed","text":"All eight small rooms are straight-edged crosses now, after the traced walls, with their openings to the corridor as they were. The slight points at the arms' ends, about 1 px, are drawn straight. I could not see 177/2 from here, so the match with it goes by your description and the data.","changed":cells+["floor-1"]},
 {"id":"F003","reply":"fixed","text":"floor-2 begins at y 812 now, 21 px before the edge, and ends at y 844. floor-1, wall-1 and wall-2 end at y 812. In the preview the floor and both walls fade out together before the chamber. compose dashed the walls there as covered; I set data-covered to no, as it is the same stairway. The chamber's wall is as it was.","changed":["floor-1","floor-2","wall-1","wall-2"]}],open('out/replies.json','w'),indent=1)
p='out/report.md';t=open(p).read()
t=t.replace("map 177/7, round r0\n\nFirst round: no feedback, no findings.","""map 177/7, round r1

**This round.** No feedback, two findings.

- F002: the eight small rooms are straight-edged crosses now, no longer octagons.
- F003: the way to 177/1 begins inside the stairs, at y 812, so its floor and walls fade out before the north-east chamber. I marked it as not covered, or its walls would be dashed.

What follows holds for the whole drawing.""")
a=t.index('- The way past the passage');t=t[:a]+"- The way to map 177/1: it fades out over the last steps of the stairs, as F003 asks, so those steps are paler than the rest.\n"
a=t.index('The drops check');b=t.index('**Unsure of.**')
t=t[:a]+"The drops check still lists 34 beside walked floor: 32 are pillar feet 5 yalms and more under the chamber floor, 2 are wall mouldings beside the last steps to 177/1, where compose now draws the wall. Three more lie at the ramp's inner bends, mouldings with the drawn wall 7 px behind them.\n\n"+t[b:]
open(p,'w').write(t)
