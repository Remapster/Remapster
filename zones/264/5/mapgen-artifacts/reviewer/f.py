import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ways, walls and both open passages match the heights and the texture, and every part of the floor can be reached. One fault: the two shapes for the hollow trunk stand away from the trunk and do not read as one."
d['new']=[{"role":"decorator","cell":"H-8/b1","box":[1006,966,1034,998],"ids":["trunk-west","trunk-east"],"severity":"medium","category":"correctness",
"title":"The sides of the hollow trunk stand off the trunk",
"text":"trunk-west (x 1007 to 1012) and trunk-east (x 1028 to 1033) are two half-moons on the bank, with a gap of about 4 px to the dashed lines at 1016 and 1024. They look like brackets or a gate, not like a fallen trunk. In the texture and in 3D from above, the trunk is one long, nearly straight tube, about 1012 to 1028 px wide and 968 to 996 px long, and its two sides lie right along the way. Right looks like this: two long, slim, slightly uneven sides, about 1012 to 1016 and 1024 to 1028, each from about 969 to 995, directly against the dashed lines, with ragged ends and no round outer bulge. The way between them stays clear and both mouths stay open."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 264/5

All 13 cells looked at. One finding, medium, for the decorator: trunk-west and trunk-east (H-8/b1).

## Unsure

- **Severity of the trunk.** Nobody goes wrong because of it. It is medium because the shapes are off their place and do not read as a trunk.
- **The giant tree at the north rim of the big eastern clearing.** In 3D its trunk and arching roots are the most striking thing there, yet the map shows only two small trees on the floor. The game map does not show it, so it is no finding. An editor may want it as a landmark.
- **The game map** fits the data nowhere that I could see. Ways and walls were judged by the heights, the texture and 3D alone.

## Checks

- reach: the 25 places it lists as meant are hilltops above the rock banks. I agree with the reason given.
- doors: _7bz is reported as walled through, but the way is open. The game's box for the door is wider than the way.
- drops: I did not go through all 116 one by one. Those I compared on the close crops are plants, loose roots, trunks or upper steps of the banks.
- lint, labels, leaders, decor-check: nothing. The map has no labels, and none are needed.
""")
