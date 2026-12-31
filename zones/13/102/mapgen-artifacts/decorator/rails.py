import math,re
W=[(770,1142),(787,1143),(804,1144),(831,1144),(854,1140),(874,1130),(891,1115),(904,1097),(911,1075),(912,1049),(912,999),(914,979),(919,965)]
E=[(1360,920),(1394,923),(1424,923),(1454,920),(1504,920),(1527,916),(1547,906),(1564,889),(1579,867),(1583,847),(1584,811)]
def smooth(p):
    o=[]
    q=[p[0]]+p+[p[-1]]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for k in range(12):
            t=k/12
            o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0,1)))
    return o+[p[-1]]
def at(s,step):
    L=[0]
    for a,b in zip(s,s[1:]): L.append(L[-1]+math.dist(a,b))
    n=round(L[-1]/step); r=[]
    for k in range(n+1):
        d=L[-1]*k/n; i=min(max(j for j in range(len(L)) if L[j]<=d+1e-9),len(s)-2)
        f=(d-L[i])/((L[i+1]-L[i]) or 1); a,b=s[i],s[i+1]
        h=math.dist(a,b) or 1
        r.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,-(b[1]-a[1])/h,(b[0]-a[0])/h))
    return r
def track(name,p):
    s=smooth(p); o=[]
    for side,g in (('a',-3.5),('b',3.5)):
        pts=at(s,14)
        o.append(f'<path id="rails-{name}-{side}" data-layer="decorations" class="rm-s-detail" d="M'+' L'.join(f'{x+nx*g:.0f},{y+ny*g:.0f}' for x,y,nx,ny in pts)+'"/>')
    t=at(s,14)[1:] if name=="west" else at(s,14)[:-1]
    d=' '.join(f'M{x-nx*7:.0f},{y-ny*7:.0f} L{x+nx*7:.0f},{y+ny*7:.0f}' for x,y,nx,ny in t)
    o.append(f'<path id="rails-{name}-ties" data-layer="decorations" class="rm-s-detail" d="{d}"/>')
    return o
def box(i,cx,cy,w,h,deg,mid=True):
    a=math.radians(deg);f=lambda x,y:f'{cx+x*math.cos(a)-y*math.sin(a):.0f},{cy+x*math.sin(a)+y*math.cos(a):.0f}'
    d='M'+' L'.join(f(*q) for q in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)))+' Z'
    if mid: d+=f' M{f(-w/2,0)} L{f(w/2,0)}'
    return f'<path id="{i}" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="{d}"/>'
g={'west-tunnel':track('west',W)+[box('cart-west',898,1105,11,16,38)],
'deck':[box('crates-north-west',1175,890,10,11,0),box('crates-south-west',1175,950,10,11,0),box('crates-north-east',1315,889,22,8,0,False),box('table',1313,950,13,12,0,False),box('crates-south-east',1328,947,9,14,20)],
'east-tunnel':track('east',E)+[box('cart-east-1',1567,900,10,14,35),box('cart-east-2',1577,886,10,14,30)]}
s=open('out/decor.svg').read()
for k,v in g.items():
    s=re.sub(rf'(<g id="{k}"[^>]*>).*?(</g>)',lambda m:m[1]+'\n'+'\n'.join(v)+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
