import json,re
t=[r for r in json.load(open('decorator.feedback.json'))['remarks'] if r['id']=='grid-signs-at-edges'][0]['text']
want=[(int(a),int(b),int(n),int(w),bool(m)) for a,b,n,w,m in re.findall(r'\((\d+), (\d+)\) (\d), (\d+)( m)?',t)]
groups=[0]*16+[90]*2+[180]*18
print(len(want))
s=open('decor.svg').read()
for i,(w,rot) in enumerate(zip(want,groups),1):
    m=re.search(r'<use id="grid-%02d"[^>]*>'%i,s)
    u=m.group(0) if m else ''
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',u))
    r=re.search(r'rotate\((\d+) ([\d.]+) ([\d.]+)\)',u)
    cx=float(a['x'])+float(a['width'])/2
    ok=[a['href'][-1]==str(w[2]),float(a['width'])==w[3],('scale(-1' in u)==w[4],(int(r[1]) if r else 0)==rot, (r is None or (float(r[2]),float(r[3]))==w[:2])]
    print(i,w,rot,ok if not all(ok) else 'ok','y+h',float(a['y'])+float(a['height']),'cx',cx)
