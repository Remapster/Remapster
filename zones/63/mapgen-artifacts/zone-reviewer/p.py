import json,re
P=json.load(open('passages.json'))['passages']
fl={}
for m in range(1,11):
    s=open(f'maps/{m}/drawing.svg').read(); L=[]
    for t in re.findall(r'<(?:path|polygon)[^>]*>',s):
        if 'data-layer="context"' in t:
            i=re.search(r'\bid="([^"]+)"',t)[1]; d=re.search(r'\b(?:d|points)="([^"]+)"',t)[1]
            n=list(map(float,re.findall(r'-?\d+\.?\d*',d))); L.append((i,min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2]),re.search(r'covered="(\w+)"',t)))
    fl[m]=L
used=set()
for p in P:
    o=[]
    for m in p['maps']:
        x,y=p['px'][str(m)]
        b=min(fl[m],key=lambda f:max(f[1]-x,x-f[3],0)+max(f[2]-y,y-f[4],0)); used.add((m,b[0]))
        o.append(f"{m}@{x},{y} {b[0]} {[round(v) for v in b[1:5]]} cov={b[5] and b[5][1]}")
    print(p['maps'],' | '.join(o))
print('unused',[(m,f) for m in fl for f in fl[m] if (m,f[0]) not in used])
