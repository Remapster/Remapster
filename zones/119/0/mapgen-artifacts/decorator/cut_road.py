import re
p='out/decor.svg'; s=open(p).read()
m=re.search(r'(<path id="road"[^>]* d=")([^"]*)(")',s); d=m[2]
CUTS=[(681,689,752),(842,849,690),(1194,1201,943),(649,656,1265)]
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def split(g,t):
    a,b,c,e=g; ab,bc,ce=lerp(a,b,t),lerp(b,c,t),lerp(c,e,t); x,y=lerp(ab,bc,t),lerp(bc,ce,t); q=lerp(x,y,t)
    return (a,ab,x,q),(q,y,ce,e)
def at(g,t): return split(g,t)[0][3]
def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def P(q): return f(q[0])+','+f(q[1])
def cut(side,x,y):
    for i,g in enumerate(side):
        for k in range(200):
            u,v=at(g,k/200),at(g,(k+1)/200)
            if abs(u[1]-y)<14 and (u[0]-x)*(v[0]-x)<=0 and u[0]!=v[0]:
                l,h=k/200,(k+1)/200
                for _ in range(40):
                    n=(l+h)/2
                    if (at(g,n)[0]-x)*(u[0]-x)>0: l=n
                    else: h=n
                A,B=split(g,h); return side[:i]+[A],[B]+side[i+1:]
    raise SystemExit(f'no crossing {x},{y}')
def draw(a,b):
    o='M'+P(a[0][0])
    for sd,pre in((a,''),(b,' L'+P(b[0][0]))):
        o+=pre+''.join(' C'+' '.join(P(q) for q in g[1:]) for g in sd)
    return o+' Z'
out=[]
for sub in re.findall(r'M[^Z]*Z',d):
    ts=re.findall(r'[MCL]|-?[\d.]+',sub); sides=[];cur=None;i=0;cmd=None
    while i<len(ts):
        if ts[i] in 'MCL': cmd=ts[i];i+=1
        if cmd in 'ML': cur=(float(ts[i]),float(ts[i+1]));i+=2;sides.append([])
        else:
            q=[(float(ts[i+j]),float(ts[i+j+1])) for j in(0,2,4)];i+=6
            sides[-1].append((cur,*q));cur=q[2]
    a,b=sides
    pts=[g[0] for g in a]
    n=0
    for x0,x1,y in CUTS:
        if not any(abs(q[0]-x0)<30 and abs(q[1]-y)<14 for q in pts): continue
        a0,_=cut(a,x0,y); _,a=cut(a,x1,y); b1,_=cut(b,x1,y); _,b0=cut(b,x0,y)
        out.append(draw(a0,b0)); b=b1;n+=1
    out.append(draw(a,b)); print('cuts',n)
assert len(out)==7
open(p,'w').write(s[:m.start(2)]+' '.join(out)+s[m.end(2):])
