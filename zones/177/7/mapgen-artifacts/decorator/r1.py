import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"treads-in-the-fade","for":["reviewer"],"text":"The treads run on over the start of floor-2 (stair-37 to stair-40, y 812 to 829), as it is the same flight. The way fades from about y 826, so only the last tread, stair-40 at y 829, lies in the fade, and it does not fade with it. It is faint and its ends still meet the walls there, so it stays.","applies_to":{"box":[1130,808,1174,840]}})
json.dump(h,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace(', round r0\n',', rounds r0 and r1\n',1)
s+='''
## Round r1

No findings or remarks for me. The drawing changed in two places: the eight cells are crosses now, and the way to map 177/1 begins at y 812 and fades out.

- Nothing of mine lies in the cells.
- The last four treads touch the changed way. They still run from wall to wall, so `decor.svg` and `labels.json` are unchanged.
- The last tread, at y 829, lies at the start of the fade and does not fade with it. It is faint and reads well in the preview, so I left it.

`decor-check` again finds nothing, and I looked at the new preview beside the game map.
'''
open(p,'w').write(s)
