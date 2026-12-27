import json,re
L={l['id']:l for l in json.load(open('labels.json'))['labels']}
t=[r for r in json.load(open('decorator.feedback.json'))['remarks'] if r['id']=='labels-balanced'][0]['text']
for ln in t.split('\n- ')[1:]:
    ln=ln.split('\n')[0]
    i=re.search(r'id (\S+), type (\w+)',ln); l=L[i[1]]
    n=lambda k:(lambda m:m and [float(x) for x in m[1].split(',')])(re.search(k+r' \[([^\]]*)\]',ln))
    lead=ln.split('leader',1)[1] if 'leader' in ln else ''
    pts=[[float(x) for x in p.split(',')] for p in re.findall(r'\[([^\]]*)\]',lead)]
    rot=re.search(r'rotate (-?\d+)',ln); al=re.search(r'align (\w+)',ln)[1]; va=re.search(r'valign (\w+)',ln)[1]
    att=re.search(r'to the (\w+) of the text',lead)
    b=l['label']; ld=l.get('leader') or {}
    ok=[i[2]==l['type'],n('anchor')==l['anchor']['map'],n('offset')==b['offset'],al==b['align'],va==b['valign'],pts==ld.get('points',[]),(att and att[1])==ld.get('attach'),(float(rot[1]) if rot else None)==b.get('rotate')]
    print(i[1],all(ok),ok if not all(ok) else '')
