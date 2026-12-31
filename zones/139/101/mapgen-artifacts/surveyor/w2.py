import json
d=json.load(open('out/trim.json'));t=d['trims'][0];o=t['ops']
t['target'].append({"source":"main","level":1,"box":[216,250,250,300],"h":[23,28.5]})
o[4]['box']=[225,125,345,170];o[4]['h']=[6,60]
o[5]['box']=[336,215,410,350];o[5]['h']=[13,46]
o.insert(5,{"op":"notfloor","box":[345,140,410,215],"h":[6,46],"why":o[5]['why']})
o.insert(2,{"op":"keep","names":["boss_ped1"],"why":"the platform of the arena, with the step up to the statue in the north"})
o.append({"op":"notfloor","box":[178,190,254,262],"h":[21.5,24.2],"why":"hillside under the arena's platform, closed in by it"})
o.append({"op":"notfloor","names":["gel_n2_01"],"box":[221,176,236,182],"h":[26,32],"why":"hillside over the cave, behind the arena's rocks"})
json.dump(d,open('out/trim.json','w'),indent=1)
