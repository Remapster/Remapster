import json
L=json.load(open('out/labels.json')); W={l['id']:l for l in json.load(open('water-names.json'))['labels']}
m={'water.cascade':('water.cascade-edellaine','gamemap: printed at (655, 498)'),'water.river':('water.rafeloux-river','gamemap: printed at (1140, 650)'),'water.sea':('water.sea-of-zafmlug','gamemap: printed at (684, 1755)')}
out=[]
for l in L['labels']:
    if l['id'] in m:
        i,n=m[l['id']]; l=dict(W[i]); l['note']=n+'; place, type and line breaks from water-names.json'
    out.append(l)
L['labels']=out
json.dump(L,open('out/labels.json','w'),indent=2,ensure_ascii=False)
