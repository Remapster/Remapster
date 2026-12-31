import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='statue-platform':
        e['text']=("A rock platform about 2 yalm high, with a statue at (930,1056), lies just inside the middle west arch. Its front edge is ledge-1, a natural line from rock bump to rock bump that shuts the arch towards the hall, as the remark statue-rock-ledge asks. An unseen wall runs there; it was tried in the game on 2026-12-30: nobody gets through, from either side, so the way has no gap and needs no one-way arrow. The line is no mistake, though the game's map draws the arch open: people go into the hall by the other arches. The floor on both sides stays.")
        e['applies_to']={'box':[908,1036,944,1076]}
    if e['id']=='narrow-door':
        e['text']=("The wall steps in by 2 px on both sides at (1184,1042), from y 1040 to 1043: the door there is 8 px wide, narrower than the 12 px corridor (R-06). The step is part of wall-1 and wall-t57526, so compose keeps it (F004). The trap door just south of it is plain floor (R-07), no hole.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F004","reply":"fixed","text":"wall-1 and wall-t57526 now step in by 2 px as part of their own line and meet wall-t28eff at (1180,1043) and wall-t60f8a at (1188,1043). The step is at y 1040, not 1039: at 1039 a slit of paper 1 px high showed between the step and the wall below. The floor follows the step. In the finished map the door is 8 px wide, line middle to line middle, and open.","changed":["wall-1","wall-t57526","floor-1"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Castle Oztroja, map 151/1, round r0

The run is for a regeneration ticket: the feedback files changed on master. Two things were asked; the rest of the drawing is as it was.

- **Remark statue-rock-ledge** (Bev): done. ledge-1 is the front edge of the statue's platform in the middle west arch of the great hall, one natural line through the points of the remark. It ends on the hall's wall at (924,1047) and (924,1065), with no gap, so the arch is shut. The two walls and the hall's floor have a point there now, so that the lines share their ends. The floor on both sides stays.
- **Finding F004**: fixed. The walls step in by 2 px on both sides of the door at (1184,1042), as part of their own line. The finished map shows the door 8 px wide in the 12 px corridor. The step is at y 1040, not at 1039 as in the example, because a slit of paper 1 px high showed there.

The last drawing left the platform without a line, so that it would not look like a wall across the way in. The test in the game settles that. The handoff statue-platform says so now.

The checks: lint and reach are clean. `doors` lists five small boxes with no wall line at them, as before: the trap door and four boxes of about 1 px beside the two real doors. Both real doors are open. `drops` lists 16 drops beside walked floor with no line near, at the thin fire stands, the statues' stones and the rock along the hall's wall; none was drawn.

Unsure of:
- the arch: the data's unseen wall in `stops.geojson` runs only along the platform's south side, x 923 to 929. That the front is shut all along rests on the test in the game that the remark reports;
- from the last run, not looked at again: the solid walls at the exit, where compose's own judgement was "covered"; laid floor in the corridors, whose ground is bare brown with walls of set stones; and the last part of the 32 px past the passages to 151/6 and 151/5, which may be longer than the real corridor.
''')
