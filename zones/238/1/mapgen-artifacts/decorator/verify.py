import json,re
t=[r for r in json.load(open('decorator.feedback.json'))['remarks'] if r['id']=='labels-as-before'][0]['text']
L={l['id']:l for l in json.load(open('out/labels.json'))['labels']}
n=0
for line in t.split('\n'):
    m=re.search(r'id (\S+), type (\w+), anchor \[([\d., -]+)\], offset \[([\d., -]+)\], align (\w+)',line)
    if not m: continue
    n+=1; l=L.pop(m[1]); f=lambda s:[float(x) for x in s.split(',')]
    b=l['label']; bad=[]
    if l['type']!=m[2]:bad.append('type')
    if l['anchor']['map']!=f(m[3]):bad.append('anchor')
    if b['offset']!=f(m[4]):bad.append('offset')
    if b['align']!=m[5]:bad.append('align')
    w=re.search(r'wrap (\d+)',line)
    if b.get('wrap')!=(int(w[1]) if w else None):bad.append('wrap')
    r=re.search(r'rotate (\d+)',line)
    if b.get('rotate')!=(int(r[1]) if r else None):bad.append('rotate')
    a=re.search(r'angle (\d+) gap (\d+) length (\d+)',line)
    if a and [l['arrow'][k] for k in('angle','gap','length')]!=[int(x) for x in a.groups()]:bad.append('arrow')
    p=re.search(r'through (.*?)(?:, wrap|$)',line)
    want=[f(x) for x in re.findall(r'\[([^\]]+)\]',p[1])] if p else None
    if want and l['leader']['points']!=want:bad.append('leader')
    if ('leader' in line)!=('leader' in l):bad.append('leader?')
    print(m[1],bad or 'ok')
print(n,'left over',list(L))
