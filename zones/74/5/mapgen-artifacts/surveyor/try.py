import json
t=json.load(open('out/trim.json'))
w="door lintels, 4 over the doorway's floor"
for b in ([205,196,307,218.5],[205,218.5,248,316],[264.8,218.5,307,316],[247,248.5,265,263.8],[247,279.3,265,316]):
    t['trims'][0]['ops'].append({"op":"notfloor","box":b,"h":[3.8 if b[1]!=279.3 else 3.8,5],"why":w})
json.dump(t,open('scratch/try.json','w'))
