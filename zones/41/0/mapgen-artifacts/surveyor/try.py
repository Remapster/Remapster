import json,sys
t=json.load(open('scratch/t2.json')); t['trims'][1]['target']=[{"source":"main","level":0}]
json.dump(t,open('scratch/try.json','w'),indent=1)
