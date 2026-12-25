import json
h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
by['tunnel']['text']=by['tunnel']['text'].replace('The tunnel is not on the game map, but players reach it.','The tunnel is not on the game map, but players reach it. It is drawn as a covered way, paper colour with two thin dashed sides, like its other half on 99/5 (F003).')
by['three-floors-drawn']['text']+=' South of the room the tunnel goes on as a covered way, so its dashes change there from the hidden wall\'s to the thinner, brown ones.'
by['passages-run-on']['text']+=' The sides past all four are dashed, since stone lies over them (F001).'
h.append({'id':'small-chambers','for':['decorator','reviewer'],'text':'The three small chambers are now straight, with eight corners, 32 px wide (F004); the original has them uneven and round. The corners are cut by 10 px, so that they meet the corridor walls. Decor fitted to the old outline may need a look.','applies_to':{'box':[1038,974,1202,1202]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{'id':'F003','reply':'fixed','text':'The tunnel is a covered way now: floor-7 is rm-f-paper and its two sides are rm-s-trail from y 1069 to y 1344. The way past the passage, floor-6, is paper too, so that nothing changes at the cut. Under the trap room its end stays a hidden wall (wall-t496a6), as the finding leaves it.','changed':['floor-7','wall-te142c','wall-t0fa1d','floor-6']},
{'id':'F004','reply':'fixed','text':'All three chambers are straight, eight corners, 32 px wide, as rm-s-wall_built, and share end points with the corridors. My folder has no drawing of 99/2, so I took the size from this map\'s texture and traced walls. The corners are cut by 10 px, which is my choice: please compare that with 99/2 at (1056, 1120).','changed':['wall-1','wall-t57526','wall-2','wall-tfe3a4','wall-4','wall-t28eff','wall-t60f8a','wall-ta22a5','floor-1']},
{'id':'F001','reply':'fixed','text':'data-covered is "yes" on floor-4 and floor-5; their shapes are as they were. The "no" on floor-5 had no reason in the game: I set it while trying to get its sides drawn, and it was the length that was missing.','changed':['floor-4','floor-5']},
],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace('# Report, map 99/1, round r0\n\nNo remarks and no findings were open.\n','''# Report, map 99/1, round r1

No remarks are open. This round answers three findings; the rest of the drawing is as after r0.

## This round

- **F003, fixed.** The tunnel is drawn as a covered way: paper colour, two thin dashed sides, also past the passage.
- **F004, fixed.** The three small chambers are straight, with eight corners, 32 px wide.
- **F001, fixed.** The ways past the passages at J-8 and I-10 have dashed sides, like the other two.
''')
t=t.replace('## Unsure\n','## Unsure\n\n- Whether the 10 px cut of the chambers\' corners is the same as on 99/2, which is not in this folder.').replace('folder.\n\n- ','folder.\n- ')
open('out/report.md','w').write(t)
