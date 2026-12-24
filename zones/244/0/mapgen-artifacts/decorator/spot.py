import re,math,numpy as np
segs=[]
for f in('drawing.svg','out/decor.svg'):
    s=open(f).read()
    for m in re.finditer(r'<path ([^>]*)/>',s):
        a=m[1]; d=re.search(r' d="([^"]*)"',a)[1]; lay=re.search(r'data-layer="([^"]*)"',a)[1]
        if lay not in('walls','walls-hidden','landmarks','stairs') or ' A' in d: continue
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',d)]
        if 'Z' in d:p.append(p[0])
        for u,v in zip(p,p[1:]):
            n=max(1,int(math.dist(u,v)/2))
            for k in range(n+1):segs.append((u[0]+(v[0]-u[0])*k/n,u[1]+(v[1]-u[1])*k/n,lay=='stairs'))
S=np.array([q for q in segs if not q[2]])
for typ,L,H in(('place',207,36),('region',184,32),('door',150,26)):
    # box as the tool gives it: L along, H across
    res=[]
    for rot in range(46,75,2):
        c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        for x in range(820,1110,3):
            for y in range(860,1240,3):
                dx,dy=S[:,0]-x,S[:,1]-y
                u=abs(dx*c+dy*s)-L/2;v=abs(-dx*s+dy*c)-H/2
                cl=np.maximum(u,v).min()
                if cl>=3:
                    hw=L/2*c+H/2*s;g=any(x-hw<g<x+hw for g in(832,960,1088))
                    res.append((math.hypot(x-902,y-1003),rot,x,y,round(cl,1),g))
    res.sort();print(typ,len(res),res[:4],'gridfree',[r for r in res if not r[5]][:4])
