import json
h=json.load(open('out/handoff.json'))
h.append({"id":"one-way-doorway-mark","for":["cartographer","reviewer"],"text":"The red bar and the small one-way arrow at the doorway south of the east hall follow the remark one-way-doorway, with its measures. The bar is 12 px wide, over the whole cut in the wall line; its ends cover the 1.5 px by which compose lengthens the wall on each side, so no gap shows. The 3D view has a brick wall behind the frame and the data lists no door: the way rests on the remark. Known and meant.","applies_to":{"box":[1140,984,1164,1032]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
a=s.index('## The remarks'); b=s.index('## Drawn before')
s=s[:a]+'''## The remarks
- one-way-doorway, new and done in this run: a red bar lies across the doorway at (1152, 1018), from wall end to wall end and as thick as the wall. A small red one-way arrow goes north from it into the east hall, its tail 1 px from the bar. Both have the measures of the remark.
- south-room-teleporter, done in the last run, unchanged: Beaucedine Glacier, type door, stands just below the south room, 16 px from the platform, so without a leader.
- stone-gate, done in the last run, unchanged: Stone Gate, type door, stands west of the corridor at the height of the door (896, 1008), without a leader. The way stays open: no bar, no arrow, no wall line.

Nothing else changed in this run: the other shapes and all five labels are the same.

'''+s[b:]
s=s.replace('No water, trees, one-way arrows or portals: the data shows none.','No water, trees or portals: the data shows none.')
s=s.rstrip()+'\n- The one-way doorway rests on the remark alone: the data lists no door there, and the 3D view shows a brick wall behind the frame.\n'
open(p,'w').write(s)
