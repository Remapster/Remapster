import json
L=json.load(open('scratch/base_labels.json'))['labels']
o={l['id']:l for l in L}
z=o['exit.zone_line:z1e0']; z['arrow']={"angle":180.0,"gap":22,"length":84}; z['label'].update(offset=[-122,30])
r=o['exit.residential:zmry']; r['arrow']={"angle":180.0,"gap":14,"length":52}; r['label'].update(offset=[-84,29])
r['label'].pop('wrap',0); z['label'].pop('wrap',0)
def lab(i,t,a,text,off,align='center',note='',leader=None,**k):
    d={"id":i,"type":t,"anchor":{"map":list(a)},"label":{"text":text,"offset":off,"align":align,"valign":"middle"}}
    for q in('wrap','rotate'):
        if q in k: d['label'][q]=k.pop(q)
    if leader: d['leader']=leader
    d.update(k); d['note']=note; L.append(d)
E1=lambda st,**k:dict(shape='elbow',start='dot',points=st,**k)
exec(open('scratch/labs.py').read())
for q in L:
    if q.pop('leader2',0): q['leader']=dict(shape='elbow',start='dot',points=[[62,0],[82,-20]],attach='bottom')
json.dump({"units":"px","labels":L},open('out/labels.json','w'),indent=1)
