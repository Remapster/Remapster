import json
t=json.load(open('out/trim.json'))
for a in (2,2.5,4,5):
    t['trims'][0]['ops'][0]['above']=a; json.dump(t,open(f'scratch/a{a}.json','w'),indent=1)
