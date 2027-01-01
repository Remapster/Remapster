import re
L=[];F=[]
for l in open('drawing.svg'):
    m=re.search(r'<path id="([^"]+)" data-layer="([^"]+)".* d="([^"]+)"',l)
    if not m: continue
    i,la,d=m.groups()
    p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',d)]
    if la=='floor-L1': F.append((i,p))
    elif i.startswith('ledge'): L.append((i,p))
stub=[]
for i,p in L:
    n=sum(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(p,p[1:]))
    if n<7: stub.append(i)
print(len(F),'bridges; stubs',len(stub),stub)
for i,p in F:
    x0,x1=min(a[0] for a in p),max(a[0] for a in p);y0,y1=min(a[1] for a in p),max(a[1] for a in p)
    e=[(j,q) for j,pp in L for q in (pp[0],pp[-1]) if x0-4<=q[0]<=x1+4 and y0-4<=q[1]<=y1+4]
    print(i,(x0,y0,x1,y1),[(j,q,'stub' if j in stub else '') for j,q in e])
