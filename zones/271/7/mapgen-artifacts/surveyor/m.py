import json
t=json.load(open('scratch/n.json'))
t['trims'][0]['ops']=t['trims'][0]['ops'][:2]
for a in (2,1.5,1):
    t['trims'][0]['ops'][0]['above']=a
    json.dump(t,open(f'scratch/m{a}.json','w'))
