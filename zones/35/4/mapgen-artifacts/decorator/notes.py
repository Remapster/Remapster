import json
ids=[f'{h}-hall.arm-ring' for h in('north','west','east','south-west','south-east')]
json.dump([
 {"id":"F002","reply":"fixed","text":"The legs of all five rings are shorter. The back leg ends 10 px from the ring's middle, 7 px from the wall line; the two side legs end 9.4 px from the middle, 6.7 px from the wall line. In the preview compose leaves every gap open, and each end room reads as one with the ring standing in it. The drawings of 35/2 and 35/3 are not in this sandbox, so I could not check that their legs end the same way.","changed":ids},
 {"id":"F001","reply":"partly","text":"The rings were already stronger, open to their arm and on three legs; this round only the legs changed (F002). The drawing of 35/2 is again not in the sandbox, so I have not copied it or compared with it. The measures used here are in the handoff entry arm-rings. To close this, somebody who sees both maps has to compare them, or send me the path of the ring on 35/2 and I take it over.","changed":ids}],
 open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
e=next(x for x in h if x['id']=='arm-rings')
e['text']=("The machine in the six-sided room at the end of each arm is not on the game map. It is a ring open towards the arm, on three legs (ticket-2026-12-31, F001, F002). In 3D the legs reach the wall; here they stop short on purpose, so that the room reads as one. "
 "Not compared with 35/2 and 35/3, whose drawings are not in the sandbox: please compare them (Z-01). The measures, from the ring's middle, with the arm to the east: class rm-f-paper rm-s-building, d = M5 -3.5 A6 6 0 1 0 5 3.5 M-6 0 L-10 0 M3 -5 L5 -8 M3 5 L5 8. "
 "The legs end 7 px (back) and 6.7 px (sides) from the wall line. compose trims the two ring ends back to the side legs, so the opening is about 10 px wide on the finished map, not 7.")
json.dump(h,open('out/handoff.json','w'),indent=2)
r=open('out/report.md').read()
i,j=r.index('F001:'),r.index('## Drawn')
r=r[:i].replace('round r1','round r0, regeneration ticket of 2026-12-31')+'''Only the five rings at the ends of the arms changed. The rest is as in the last run.

- **ticket-2026-12-31**: done in part. The rings were already strong, open towards their arm and on three legs. Their legs are now shorter. That they are the drawing of 35/2, and that the legs match 35/2 and 35/3, is not checked: those drawings are not in the sandbox.
- **F002**: fixed. The legs end 7 px (back) and 6.7 px (sides) from the wall line. In the preview all five rooms read as one.
- **F001**: partly. The comparison with 35/2 is still to do. The measures are in `handoff.json`, `arm-rings`.

'''+r[j:]
a=r.index('- The lift machines are drawn'); b=r.index('- The band round')
r=r[:a]+"- Whether size, line, opening and legs of the rings are the same as on 35/2 and 35/3. Somebody who sees the three maps has to compare them.\n- compose trims the ends of each ring back to the side legs, so the opening is about 10 px wide on the finished map, not the 7 px of `decor.svg`.\n"+r[b:]
open('out/report.md','w').write(r)
