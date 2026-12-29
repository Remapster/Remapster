s=open('scratch/draw.py').read()
s=s.replace("'context':'way'","'context':'floor'")
s=s.replace("s=open('drawing.svg').read()\n",'''
def pts(d): return [tuple(map(int,m)) for m in re.findall(r'(-?\\d+),(-?\\d+)',d)]
def seg(p,a,b):
    L=(b[0]-a[0])**2+(b[1]-a[1])**2; t=max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/L))
    return ((p[0]-a[0]-t*(b[0]-a[0]))**2+(p[1]-a[1]-t*(b[1]-a[1]))**2)**.5
def off(p,l): return min(seg(p,a,b) for a,b in zip(l,l[1:]))
def samples(l):
    for a,b in zip(l,l[1:]):
        k=int(max(abs(a[0]-b[0]),abs(a[1]-b[1])));
        for i in range(k+1): yield (a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k)
tr={m[0]:pts(m[1]) for m in re.findall(r'<path id="(wall-t\\w+)".*? d="([^"]*)"',open('walls.svg').read())}
used={}
mine=[(g,i,pts(e)) for g in G for i,e in enumerate(G[g]) if 'data-layer="walls"' in e]
cand=[]
for g,i,l in mine:
    for k,t in tr.items():
        a=list(samples(l)); c=sum(off(p,t)<=7 for p in a)/len(a); b=list(samples(t)); d=sum(off(p,l)<=7 for p in b)/len(b)
        if c>.6 and d>.6: cand.append((c*d,g,i,k))
for q,g,i,k in sorted(cand,reverse=True):
    if (g,i) in used or k in used.values(): continue
    used[g,i]=k; G[g][i]=re.sub('id="[^"]*"','id="%s"'%k,G[g][i])
print(len(mine),'walls',len(used),'with a traced id')
s=open('drawing.svg').read()
''')
open('scratch/draw.py','w').write(s)
