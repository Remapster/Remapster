import json
p='out/trim.json'; t=json.load(open(p)); u=t['trims'][1]
u['why']="the lowest floor everywhere: the ground storey of the seven storehouses, and the stream bed under the rope bridge and its two rock abutments; the rest is the same floor as in street"
u['target']=[{"source":"main","level":0}]
u['exclude']=[{"box":[218.4,244.6,229.6,267.3],"h":[12,21]}]
json.dump(t,open(p,'w'),indent=1)
