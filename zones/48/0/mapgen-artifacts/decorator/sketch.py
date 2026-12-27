import json,re
fb=json.load(open('decorator.feedback.json'))['remarks'][0]['text']
d=json.load(open('out/labels.json')); by={l['id']:l for l in d['labels']}
n=lambda s:json.loads('['+s+']')
done=[]
for ln in fb.split('\n'):
    m=re.match(r'- (.+?): id (\S+), type (\w+), anchor \[(.*?)\], offset \[(.*?)\], align (\w+), valign (\w+)(.*)',ln)
    if not m: continue
    name,i,t,a,o,al,va,rest=m.groups()
    l=by[i]; assert l['label']['text']==name,(l,name)
    l['type']=t; l['anchor']={'map':n(a)}
    lab={'align':al,'offset':n(o),'text':name,'valign':va}
    r=re.search(r'rotate (-?\d+)',rest); w=re.search(r'wrap (\d+)',rest)
    if r: lab['rotate']=int(r[1])
    if w: lab['wrap']=int(w[1])
    l['label']=lab
    l.pop('leader',None)
    r=re.search(r'arrow angle (\d+) gap (\d+) length (\d+)',rest)
    if r: l['arrow']={'angle':float(r[1]),'gap':int(r[2]),'length':int(r[3])}
    r=re.search(r'leader straight from a dot through (.*) to the (\w+) of',rest)
    if r: l['leader']={'attach':r[2],'points':[n(p) for p in re.findall(r'\[(.*?)\]',r[1])],'shape':'straight','start':'dot'}
    src=l['note'].split(';')[0]
    l['note']=src+'; feedback: labels-after-sketch, placed as given there'
    done.append(i)
w=json.load(open('water-names.json'))['labels'][0]
if 'place.moat' in by:
    k=d['labels'].index(by['place.moat'])
    w['label']['offset']=[0,-4]
    d['labels'][k]={**w,'note':'gamemap: printed at (926, 817); place, type and id from water-names.json, 4 px up, clear of the grid line at y 832'}
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
print(len(done),done)
