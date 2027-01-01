import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the whole arena truly: hall, throne room, terrace with its porch, bridge and end platform. The rim is closed all round, both openings are open, and nothing is invented round it. One small blemish at the hall stairs is left."
d['coverage']['E-8']="stairs match the texture step for step, hall edge closed as a ledge with its shadow; the first step's ends hang loose west of the side walls (low)"
d['new']=[{"role":"decorator","cell":"E-8/b2","box":[608,994,628,1054],"ids":["stairs-hall-cheek-n","stairs-hall-cheek-s"],"severity":"low","category":"correctness","title":"The first step of the hall stairs ends in the open",
"text":"stairs-hall-1 ends at (620, 997) and (620, 1051), but the side-wall lines stairs-hall-cheek-n and stairs-hall-cheek-s begin only at x 624. The step's two ends hang loose, 4 px short of the lines; every other step ends on them. In the texture map the side walls run on west past the first step. Right: both lines begin at x 620, so that the first step ends on them too."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']))
