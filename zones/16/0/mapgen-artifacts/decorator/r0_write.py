import json
h=[e for e in json.load(open('out/handoff.json')) if e['id']=='gate-end-structures']
h=[
{"id":"spire-landmark","for":["reviewer"],"applies_to":{"box":[1404,883,1476,968]},"text":"By remark spire-tower-from-front the Spire of Holla is the stencil spire, a tower from the front, on the floor the cartographer drew. The game map shows it as a dark blot, from above. The difference is meant."},
{"id":"exit-without-arrow","for":["reviewer"],"applies_to":{"box":[1420,870,1780,1090]},"text":"By remark spire-no-exit-arrow the exit z0g0 has no arrow, and its name stands right of the tower with no leader. svgq.py labels says that it is 177 px from what it names: it measures from the exit at 1440,1088, which is kept as the anchor. The name is about 57 px from the tower."},
{"id":"grid-pieces","for":["reviewer"],"applies_to":{"box":[1512,696,1572,734]},"text":"The 36 pieces of remark grid-signs-at-edges are grid-01 to grid-36, in the order of the remark. 35 stand at the px it gives. grid-27 (L-5) stands at 1539,699 in place of 1543,699: there its bars reached 3.6 px over the edge of the narrow neck, onto floor. Four of the large pieces, grid-12, grid-19, grid-21 and grid-26, have a corner of the foot 1.5 to 2.2 px past the middle of a slanted edge line, about as far as the line is thick."},
]+h
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
t=open('out/report.md').read()
i=t.index('## This run, round r0')
old=t[i:].replace('## This run, round r0','## Earlier run, round r0 (yard-fences-missing)',1)
old=old.replace('The sections below are from the run before this one.\n\n','')
j=old.index('## Unsure')
old,uns=old[:j],old[j:]
uns='\n'.join(l for l in uns.splitlines() if not l.startswith('- The exit label could go back'))
new='''# Decorator, map 16/0, r0

## This run, round r0

Three remarks, no findings. All three are done.

- spire-tower-from-front: the drawing from above (spire-platform, spire-outer, spire-tower, spire-core) is gone. The stencil spire stands in its place in its own size, 71 by 85 px, its middle at 1440,925 and its foot at y 966, with no paper colour under it.
- spire-no-exit-arrow: the arrow is gone; the entry of the exit, its anchor and its link stay. The name stands right of the tower on one line, its left end near x 1534, its middle at y 912 to 915, with no leader. It is 14 px clear of the ground of the Spire.
- grid-signs-at-edges: all 36 pieces are drawn (grid-01 to grid-36, in the order of the remark), with the number, width, turn and mirroring it gives. 35 stand at its px. The one in L-5 is moved 4 px west, from 1543,699 to 1539,699, as its bars lay on the floor of the narrow neck. No piece touches a gate, the name or another piece.
- Unchanged: the three gate end signs. No water, no stairs.
- Looked at: the whole preview and every island close up, and the game map beside it. The label, leader and decor checks are clean, but for the note that the name is 177 px from the exit, which is meant.

The scripts are scratch/r0_decor.py (draws the pieces from the text of the remark) and scratch/r0_check.py (measures them against floor and walls).

'''
uns=uns.rstrip()+'''
- The piece in K-7 (1393,866) stands on a slope: its left leg ends a few px above the edge line. The px of the remark are kept.
- Four large pieces (K-9, E-5, D-7, K-5) have a corner of the foot 1.5 to 2.2 px past the middle of a slanted edge line. It hardly shows, so the px of the remark are kept.
- The exit to Hall of Transferrence (F004) still has no name.
'''
open('out/report.md','w').write(new+old+uns)
