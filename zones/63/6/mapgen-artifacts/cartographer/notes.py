import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='small-lava':
        a="Three are rings with a rock in the middle that has no line of its own: about 8 px wide, at 852,1203 in wall-36, at 909,1236 in wall-37 and at 1293,1172 in wall-38."
        assert a in e['text']
        e['text']=e['text'].replace(a,"Three are rings round a rock about 7 px wide, which has a closed outline of its own since ticket-2026-12-31: wall-43 at 852,1203 in wall-36, wall-44 at 909,1236 in wall-37 and wall-45 at 1293,1172 in wall-38. These outlines are rock, no pit or hole: no mark, bare paper inside. The lava fills only the ring, from the pool's line up to the rock's line, with no strip of paper between.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
i=s.index('## This round'); j=s.index('## What the drawing holds')
s=s[:i].replace('round r2','round r0 of the run for ticket-2026-12-31')+"""## This round
- ticket-2026-12-31, done: the rocks in the middle of the ring pools have a small closed natural outline each, along the inner edge of the lava in the texturemap, without a pit or hole mark: wall-43 in wall-36 (852,1203), wall-44 in wall-37 (909,1236) and wall-45 in wall-38 (1293,1172). Inside them is bare paper, as the floor was already cut out there.
- Nothing else in the drawing changed.

"""+s[j:]
a="- The rocks in the middle of three small pools have no line. I cannot see how map 63/2 draws its own.\n"
assert a in s
s=s.replace(a,"- The three rocks are about 7 px wide, so their open middle is only about 4 px. I cannot see wall-12 to wall-14 on map 63/2 from here, so whether they look alike is for the reviewer to compare.\n- The lava is not in my preview: whether its fill meets the new lines shows only after the decorator's work.\n")
s=s.replace("F002 decides that they are drawn.","F002 decides that they are drawn.\n- `svgq.py finish` also lists 57 drops beside walked floor with no line. I did not go through them again this round; the three new lines add none.")
open(p,'w').write(s)
