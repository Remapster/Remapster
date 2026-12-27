import json
p='out/labels.json'; d=json.load(open(p))
# id: anchor (end of the drawn way), angle, gap, length, offset, align, valign
S={'z460':((1408,800),0,6,44,(74,0),'left','middle'),
'z462':((1248,1152),210,14,28,(-54,-36),'right','middle'),
'z464':((928,896),270,6,40,(0,-92),'center','middle'),
'z466':((1056,1344),270,6,28,(18,-70),'center','middle'),
'z468':((1127,1024),350,8,32,(54,-6),'left','middle')}
for l in d['labels']:
    a,an,g,n,o,al,v=S[l['id'][-4:]]
    l['anchor']['map']=list(a); l['arrow']={'angle':an,'gap':g,'length':n}
    l['label'].update(offset=list(o),align=al,valign=v)
json.dump(d,open(p,'w'),indent=2)
