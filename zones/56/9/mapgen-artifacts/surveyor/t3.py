import json
t=json.load(open('out/trim.json'))
b=t['trims'][1]
b['target']=[{"source":"main"}]
b['exclude']=[{"source":"main","box":[177,259,191,267],"h":[18.6,23.5]},
{"source":"main","level":1,"box":[206,262,210,282],"h":[12.4,19.3]},
{"source":"main","level":1,"box":[214,286,234,290],"h":[12.4,19.3]}]
json.dump(t,open('out/trim.json','w'),indent=1)
