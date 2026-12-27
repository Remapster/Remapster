import json
t=json.load(open('out/trim.json'));L=t['trims'][0];o=L['ops']
o[:]=[x for x in o if not x['why'].startswith('the cliffs')]
for x in o:
    if x['why'].startswith("the Metalworks' outer"):
        x['ids']=["0:%d"%i for i in [11,14,15,19,20,28,29,37,38,45,51,52,57,58,91]]
json.dump(t,open('out/trim.json','w'),indent=1)
