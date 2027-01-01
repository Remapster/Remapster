import json,sys
t=json.load(open('out/trim.json')); b=t['trims'][0]
b['ops']=[b['ops'][0]]+[dict(o,op='notfloor',why='test') for o in json.loads(sys.argv[1])]
json.dump(t,open('scratch/t.json','w'))
