import json
t=json.load(open('out/trim.json'));L=t['trims'][0]
L['target']=[{"source":"main","level":0},{"source":"main","level":1,"h":[1.6,3.1]}]
o=L['ops'];del o[1]
o[1]['box']=[341.8,262.0,346.2,266.0]
L['why']="the only storey: the stairs down from the entrance, the grid of chambers, the large hall and the round end chamber, with the platforms of the six devices"
json.dump(t,open('out/trim.json','w'),indent=1)
for a in (1.5,5,8):
  o[0]['above']=a;json.dump(t,open(f'scratch/t{a}.json','w'),indent=1)
