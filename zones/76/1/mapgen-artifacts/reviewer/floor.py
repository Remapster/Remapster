import re
t=open('drawing.svg').read()
P={}
F=[];W=set()
def edges(d):
    for sub in re.split(r'(?=M)',d):
        p=[tuple(map(float,x.split(','))) for x in re.findall(r'[-\d.]+,[-\d.]+',sub)]
        if not p: continue
        if 'Z' in sub.upper(): p.append(p[0])
        for a,b in zip(p,p[1:]):
            if a!=b: yield a,b
def units(a,b):
    o=0 if a[1]==b[1] else 1
    assert a[1-o]==b[1-o],(a,b)
    lo,hi=sorted((a[o],b[o]))
    for k in range(int(lo),int(hi)): yield (o,a[1-o],k)
f={}
for m in re.finditer(r'<path\b[^>]*>',t):
    s=m.group(0);d=re.search(r'\bd="([^"]+)"',s).group(1);i=re.search(r'\bid="([^"]+)"',s).group(1)
    for a,b in edges(d):
        for u in units(a,b):
            if 'floor-L0' in s: f[u]=f.get(u,0)+1
            else: W.add(u)
fe={u for u,n in f.items() if n==1}
print('floor edge with no wall',len(fe-W),sorted(fe-W)[:60]);print('wall off floor edge',len(W-fe),sorted(W-fe)[:10],sorted(W-fe)[-10:])
