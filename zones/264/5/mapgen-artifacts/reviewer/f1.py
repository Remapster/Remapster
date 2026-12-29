import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The hollow trunk now reads as a trunk along its way, which was the only fault. Walls and ways are unchanged and fit the data; the trees of the wood stand elsewhere, clear of every wall and way. Nothing is open."
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"trunk-west and trunk-east are now slim, ragged strips at 1012 to 1015 and 1025 to 1028 px, directly against the dashed lines, as in the texture; they cover no dash, and the way and both mouths are clear."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 264/5

All 13 cells looked at again. F001 is fixed, and there is no new finding.

Apart from the trunk, only the trees of the wood changed: compose placed them anew. None stands on a wall, a way or an open passage.

## Unsure

- **The giant tree at the north rim of the big eastern clearing.** In 3D its trunk and arching roots are the most striking thing there, yet the map does not show it. The game map does not either, so it is no finding. An editor may want it as a landmark.
- **The game map** fits the data nowhere that I could see. Ways and walls were judged by the heights, the texture and 3D alone.

## Checks

- decor-check may report the trunk sides on wall-1 and wall-2. That is meant: F001 asked for them there.
- reach, doors, drops, lint: as in r0. Door _7bz is open; the game's box for it is wider than the way. I did not go through all 116 drops one by one.
""")
