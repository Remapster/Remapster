import json
p='out/trim.json'; d=json.load(open(p)); b=d['trims'][1]
b['exclude']=[{"source":"main","box":x,"h":[10,11.8]} for x in ([248,204,253.2,208.2],[255,205.6,259.4,209.4],[259,210.2,263.2,213.8])]
json.dump(d,open(p,'w'),indent=1)
