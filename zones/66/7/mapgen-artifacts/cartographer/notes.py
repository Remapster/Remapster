import json,re
ring=re.search(r'M998,1216 [^Z]*Z',open('out/drawing.svg').read()).group(0)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='hut-west':
        e['applies_to']={'box':[828,914,857,943]}
        e['text']=("The beastmen hut against the west wall (F008, the decorator's). Measured in mg view from straight above: the deck runs from y 915 to 941 and its front stands at x 855, as F008 says; its long sides are straight west of x 847. The roof on it covers about 834 to 850 by 920 to 935, and the small six-sided cap on that about 838 to 846 by 925 to 931, its middle at 842,928. Trees hide the west end, so x 828 is only the mirror of the front. wall-15, the hut's front, now lies about 1 px inside the eight-sided deck of F008, so the deck's fill and line cover it whole; the deck also covers wall-2 between 846,916 and 846,941. Both walls stay on purpose: people cannot go in, and the floor behind wall-15 is the hut's own ground.")
    if e['id']=='south-court-pool':
        e['text']=("The dark shape in the south court is a pool, no pit, whatever the older notes in the brief say (F004). Its hole in floor-1 now has soft bends (F007). There is no wall line round it: the decorator draws the water and its edge, and pool-south must take over exactly this outline, curves included, or a gap shows: "+ring)
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F007","reply":"fixed","text":"The hole in floor-1 is now drawn in soft curves with no hard corner. It keeps its shape, place and size: the outline moves at most 1.9 px. The new outline is in the handoff south-court-pool, for pool-south to follow; until the decorator does, the old pool-south does not fit it.","changed":["floor-1"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
i=r.index('## This round'); 
new='''## This round
The ticket names two faults. There were no remarks.
- The pool (F007): the hole in floor-1 has soft bends in place of some 40 straight pieces. Its outline moves at most 1.9 px and its area stays the same. The decorator lays pool-south on the new outline, which is in the handoff.
- The hut in the west (F008, the decorator's): I checked its place in 3D, and the measures of F008 fit. wall-15, its front, moved in by about 1 px, so that the whole deck covers it and no second line shows at the front.
- Nothing else changed.

## The run of 2026-12-28, its last round
'''
r=r[:i]+new+r[i+len('## This round\n'):]
r=r.replace('round r2','round r0 of the second run',1).replace('There were no remarks.\n\n## This round','## This round',1)
r=r.replace('## Unsure\n',"## Unsure\n- How far the hut's deck reaches west: trees hide that end in 3D, and x 828 is the mirror of its front.\n- I cannot see 66/3 or 66/5 from here, so the likeness to them is for the decorator and the reviewer to check.\n")
open('out/report.md','w').write(r)
