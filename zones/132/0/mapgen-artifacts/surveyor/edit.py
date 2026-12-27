import json
p='out/trim.json';d=json.load(open(p));b=d['trims'][1]
b['why']="the hollow in the rock at I-7, under the top of the rock"
b['target']=[s for s in b['target'] if s['box'][:2]==[281,210]]
assert len(b['target'])==1
b['ops'][1]={"op":"cut","h":-6,"box":[278,207,290,220],"why":"the rock over the hollow, whose floor lies at -12 to -8"}
json.dump(d,open(p,'w'),indent=1)
