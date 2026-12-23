s=open('scratch/build.py').read()
s=s.replace('CUT=[','''def chaikin(p,closed,n=2):
    for _ in range(n):
        q=[]
        m=len(p)
        for i in range(m if closed else m-1):
            a,b=p[i],p[(i+1)%m]
            q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        p=q if closed else [p[0]]+q[1:-1]+[p[-1]]
    return p
def smooth(s,closed):
    p=P(s)
    if closed:
        cx=sum(x for x,_ in p)/len(p); cy=sum(y for _,y in p)/len(p)
        p=[(cx+(x-cx)*1.08,cy+(y-cy)*1.08) for x,y in p]
    p=chaikin(p,closed)
    g=(Polygon(p) if closed else LineString(p)).simplify(.35)
    c=list(g.exterior.coords)[:-1] if closed else list(g.coords)
    o=[]
    for x,y in c:
        q=(round(x),round(y))
        if not o or o[-1]!=q: o.append(q)
    return " ".join(f"{x},{y}" for x,y in o)
SH=[(a,smooth(p,False)) for a,p in SH]
POOL=[(a,smooth(p,True)) for a,p in POOL]
# walls that run on into each other become one line (a joint shows as a notch in the finished map)
from collections import Counter
W=[(a,t,P(p)) for a,t,p in W]
again=True
while again:
    again=False
    deg=Counter(e for w in W for e in (w[2][0],w[2][-1]))
    for i,w in enumerate(W):
        for j,v in enumerate(W):
            if i==j or again: continue
            for q in (v[2],v[2][::-1]):
                if w[2][-1]==q[0] and deg[q[0]]==2:
                    big=w if len(w[2])>=len(v[2]) and w[1] else (v if v[1] else w)
                    W[i]=(big[0],big[1],w[2]+q[1:]); W.pop(j); again=True; break
                if w[2][0]==q[0] and deg[q[0]]==2:
                    big=w if len(w[2])>=len(v[2]) and w[1] else (v if v[1] else w)
                    W[i]=(big[0],big[1],w[2][::-1]+q[1:]); W.pop(j); again=True; break
        if again: break
W=[(a,t," ".join(f"{x},{y}" for x,y in p)) for a,t,p in W]
CUT=[''',1)
open('scratch/build.py','w').write(s)
