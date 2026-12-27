import json
p='out/labels.json';d=json.load(open(p))
v={'z1w2':(1056,1280,45,80,162,'(1106, 1446)'),'z1w8':(1186,840,62,78,-192,'(998, 639), one name for both north exits'),'z1wa':(800,893,65,82,-245,'(998, 639), one name for both north exits')}
for l in d['labels']:
    x,y,g,n,o,w=v[l['id'].split(':')[1]]
    l['anchor']['map']=[x,y];l['arrow'].update(gap=g,length=n)
    l['label'].update(offset=[0,o],valign='middle');l['label'].pop('wrap',None)
    l['note']='gamemap: printed at '+w+'; '+l['note']
json.dump(d,open(p,'w'),indent=1)
