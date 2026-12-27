import json
t=json.load(open('out/trim.json'))
t['trims'][0]['exclude']=[{"source":"main","box":[512,0,560,512]}]
json.dump(t,open('scratch/trim-ex.json','w'))
