import json
p='out/trim.json';d=json.load(open(p))
for t,k in zip(d['trims'],('exclude','target')):
    t[k]=t[k][:3]+[{"source":"main","box":b,"h":[0,34]} for b in ([202,186,212.4,193],[212.4,186.9,218.4,193],[218.4,186,222,193])]
json.dump(d,open(p,'w'),indent=1)
