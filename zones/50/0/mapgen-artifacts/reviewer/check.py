import json,re
r=[x for x in json.load(open('decorator.feedback.json'))['remarks'] if x['id']=='labels-after-sketch'][0]['text']
L={l['id']:l for l in json.load(open('labels.json'))['labels']}
n=0
for ln in r.split('\n'):
    m=re.match(r'- (.+?): id (\S+), type (\w+), anchor (\[.*?\]), offset (\[.*?\])(.*)',ln)
    if not m: continue
    n+=1;name,i,t,a,o,rest=m.groups();l=L[i];b=l['label'];bad=[]
    if l['type']!=t:bad.append('type')
    if l['anchor']['map']!=json.loads(a):bad.append('anchor')
    if b['offset']!=json.loads(o):bad.append('offset')
    for k in('align','valign','rotate','wrap'):
        q=re.search(k+r' (\w+)',rest)
        if q and k=='align': q=re.search(r'(?<!v)align (\w+)',rest)
        if str(b.get(k))!=(q.group(1) if q else 'None'):bad.append(k)
    q=re.search(r'arrow angle (\d+) gap (\d+) length (\d+)',rest)
    if ([l['arrow'][k] for k in('angle','gap','length')] if 'arrow' in l else None)!=([int(x) for x in q.groups()] if q else None):bad.append('arrow')
    q=re.search(r'through (\[.*?\])',rest)
    if ('leader' in l)!=('leader' in rest) or ('leader' in l and l['leader']['points']!=([json.loads(q.group(1))] if q else [])):bad.append('leader')
    print(i,b['text'],bad or 'ok')
print(n,len(L))
d=open('decor.svg').read()
for p in re.findall(r'<path id=.*?/>',r):print(p in d)
