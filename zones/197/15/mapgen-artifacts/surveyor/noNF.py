import json
t=json.load(open('scratch/t1.5.json'));t['trims'][0]['ops']=[o for o in t['trims'][0]['ops'] if o['op']!='notfloor']
json.dump(t,open('scratch/nonf.json','w'))
