import re,math
s=open('drawing.svg').read()
P={}
for m in re.finditer(r'<path[^>]*>',s):
    t=m.group(0); i=re.search(r'\bid="(wall-\d+)"',t)
    if not i: continue
    d=re.search(r'\bd="([^"]+)"',t).group(1)
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
    p=list(zip(n[::2],n[1::2]))
    if 'z' in d.lower(): p.append(p[0])
    q=[]
    for a,b in zip(p,p[1:]):
        k=max(1,int(math.dist(a,b)))
        q+=[(a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k) for j in range(k)]
    P[i.group(1)]=q
def g(a,b,box=None):
    A=[p for p in P[a] if not box or box[0]<=p[0]<=box[2] and box[1]<=p[1]<=box[3]]
    r=[(min((math.dist(p,q),q) for q in P[b]),p) for p in A]
    r.sort(); print(a,b,box,'min',round(r[0][0][0],1),'at',r[0][1],r[0][0][1])
g('wall-30','wall-31'); g('wall-31','wall-22'); g('wall-32','wall-22'); g('wall-31','wall-17'); g('wall-30','wall-17'); g('wall-32','wall-17'); g('wall-22','wall-17')
for x in range(960,1045,10):
    a=[p for p in P['wall-30'] if abs(p[0]-x)<1]; 
    if a:
        p=max(a,key=lambda p:p[1]); print(x,p,round(min(math.dist(p,q) for q in P['wall-31']),1))
for x in range(1285,1350,10):
    a=[p for p in P['wall-32'] if abs(p[0]-x)<1]
    if a:
        p=max(a,key=lambda p:p[1]); print(x,p,round(min(math.dist(p,q) for q in P['wall-22']),1))
