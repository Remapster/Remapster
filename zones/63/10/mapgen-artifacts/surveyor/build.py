import json,sys
t=json.load(open('scratch/keep-lava.json'));ops=t['trims'][0]['ops']
for name,b in [('north-west',[246.6,243.4,253.3,244.5]),('north-east',[267.5,246.6,268.6,253.3]),('south-west',[242.7,267.4,249.4,268.6]),('south',[259.4,258.7,260.5,265.5]),('south-east',[283.5,262.6,284.6,269.3])]:
    ops.append({"op":"notfloor","box":b,"h":[47.3,47.4],"why":f"edge of the flat plate over the lava in the {name} pool of the hall: it runs on under the pool's rock rim, 2 yalm below the floor, where nobody gets"})
if len(sys.argv)>1: ops.append(json.loads(sys.argv[1]))
json.dump(t,open('out/trim.json','w'),indent=1)
