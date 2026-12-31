# Castle Oztroja, map 151/1, round r0

The run is for a regeneration ticket: the feedback files changed on master. Two things were asked; the rest of the drawing is as it was.

- **Remark statue-rock-ledge** (Bev): done. ledge-1 is the front edge of the statue's platform in the middle west arch of the great hall, one natural line through the points of the remark. It ends on the hall's wall at (924,1047) and (924,1065), with no gap, so the arch is shut. The two walls and the hall's floor have a point there now, so that the lines share their ends. The floor on both sides stays.
- **Finding F004**: fixed. The walls step in by 2 px on both sides of the door at (1184,1042), as part of their own line. The finished map shows the door 8 px wide in the 12 px corridor. The step is at y 1040, not at 1039 as in the example, because a slit of paper 1 px high showed there.

The last drawing left the platform without a line, so that it would not look like a wall across the way in. The test in the game settles that. The handoff statue-platform says so now.

The checks: lint and reach are clean. `doors` lists five small boxes with no wall line at them, as before: the trap door and four boxes of about 1 px beside the two real doors. Both real doors are open. `drops` lists 16 drops beside walked floor with no line near, at the thin fire stands, the statues' stones and the rock along the hall's wall; none was drawn.

Unsure of:
- the arch: the data's unseen wall in `stops.geojson` runs only along the platform's south side, x 923 to 929. That the front is shut all along rests on the test in the game that the remark reports;
- the six rocks in the hall: W-08 now asks for bare paper inside such rocks, while F001 gave them a rock fill. The outlines stay; the handoff hall-pillars asks the decorator and the reviewer to settle the fill;
- from the last run, not looked at again: the solid walls at the exit, where compose's own judgement was "covered"; laid floor in the corridors, whose ground is bare brown with walls of set stones; and the last part of the 32 px past the passages to 151/6 and 151/5, which may be longer than the real corridor.
