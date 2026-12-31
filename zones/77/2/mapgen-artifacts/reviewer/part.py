import re,math
def segs(f,pat):
    out=[]
    for m in re.finditer(r'<path[^>]*>',open(f).read()):
        t=m.group(0)
        i=re.search(r'\bid="([^"]*)"',t); d=re.search(r'\bd="([^"]*)"',t)
        if not i or not d or not re.match(pat,i.group(1)): continue
        cur=None;pts=[]
        for c,x,y in re.findall(r'([MLml]?)\s*(-?[\d.]+)[ ,]+(-?[\d.]+)',d.group(1)):
            p=(float(x),float(y))
            if c in 'Mm' and c: cur=p; continue
            if cur: out.append((i.group(1),cur,p))
            cur=p
    return out
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
    t=0 if L==0 else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
D=segs('drawing.svg','(wall|ledge)');W=segs('walls.svg','(wall|ledge)')
def cmp(A,B,name,lim=5):
    r={}
    for i,a,b in A:
        n=max(1,int(math.dist(a,b)/3))
        for k in range(n+1):
            p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
            if p[0]<640: continue
            if min(dist(p,c,d) for _,c,d in B)>lim: r.setdefault(i,[]).append((round(p[0]),round(p[1])))
    print(name,len(A),len(B))
    for i,v in r.items(): print(' ',i,len(v),v[0],v[len(v)//2],v[-1])
cmp(D,W,'drawn, not traced');cmp(W,D,'traced, not drawn')
