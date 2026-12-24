import json
p='out/labels.json';d=json.load(open(p))
S={'z3y6':(338,54,72,[-8,-80],'center'),'z3y2':(156,46,76,[-128,56],'right'),'z3y4':(205,46,76,[-128,-56],'right')}
for l in d['labels']:
    a,g,n,o,al=S[l['id'].split(':')[1]]
    l['arrow'].update(angle=a,gap=g,length=n); l['label'].update(offset=o,align=al)
    l['note']+='; the game map prints no exit names; arrow turned to run on from the end of the drawn road'
json.dump(d,open(p,'w'),indent=2)
