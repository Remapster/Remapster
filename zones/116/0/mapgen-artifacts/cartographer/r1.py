import re,heapq,numpy as np,subprocess
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import LineString
# start from the r0 drawing each time
s=subprocess.run(['git','show','eea1a0e:./out/drawing.svg'],capture_output=True,text=True).stdout
def el(i): return re.search(r'<path id="%s"[^>]*/>'%re.escape(i),s)[0]
def setd(i,f):
    global s
    e=el(i); d=re.search(r' d="([^"]*)"',e)[1]; n=f(d) if callable(f) else f
    assert n!=d,(i,d[:80]); s=s.replace(e,e.replace(' d="'+d+'"',' d="'+n+'"'))
def rep(a,b):
    def f(d): assert d.count(a)==1,(a,d.count(a)); return d.replace(a,b)
    return f
def flex(i,old,new):
    # points in either direction
    d=re.search(r' d="([^"]*)"',el(i))[1]
    o=old.split();n=new.split()
    for O,N in ((o,n),(o[::-1],n[::-1])):
        k=' L'.join(O)
        if d.count(k)==1: return setd(i,rep(k,' L'.join(N)))
    raise SystemExit((i,old))
# F002 north bridge
setd('wall-16','M839,616 L852,616'); setd('wall-17','M838,622 L851,622'); setd('floor-7','M836,616 L855,616 L854,622 L835,622 Z')
flex('wall-32','840,613 842,609','839,616 842,609'); flex('wall-34','854,606 854,612 854,613','854,606 852,616')
flex('wall-31','838,624 841,621 840,620','838,624 838,622'); flex('wall-35','852,620 847,622 850,625 858,650','851,622 851,626 858,650')
flex('floor-5','838,624 841,621 838,617 842,609','838,624 838,622 839,616 842,609')
flex('floor-6','854,606 854,612 856,618 847,622 850,625','854,606 852,616 851,622 851,626')
# middle bridge
setd('wall-18','M998,1064 L1012,1064'); setd('floor-8','M995,1064 L1015,1064 L1014,1070 L994,1070 Z')
flex('wall-31','999,1062 1001,1058','998,1064 1001,1058'); flex('wall-30','997,1078 998,1071 997,1070','997,1078 997,1070')
flex('wall-22','1015,1045 1013,1061 1013,1062','1015,1045 1012,1064'); flex('wall-23','1011,1070 1010,1071 1014,1089','1011,1070 1014,1089')
flex('floor-5','997,1078 998,1071 994,1067 995,1063 999,1062 1001,1058','997,1078 997,1070 998,1064 1001,1058')
flex('floor-4','1013,1061 1015,1067 1010,1071','1012,1064 1011,1070')
# F003
mid='854,1242 862,1247 861,1254 858,1262 860,1271 867,1277 872,1284 873,1291 880,1295'.split()
setd('wall-42','M'+' L'.join('907,1298 900,1304 892,1304 884,1299'.split()+mid[::-1]+'849,1235 846,1227 840,1220 840,1213 846,1206'.split()))
s=s.replace(el('wall-43')+'\n','')
flex('floor-27','853,1243 864,1242 864,1280 869,1282 870,1290 880,1295',' '.join(mid))
# F001 beach: one kind of line
e=el('wall-t1a918.2'); s=s.replace(e,e.replace('rm-s-wall"','rm-s-water_edge"'))
flex('wall-9','1000,1573 995,1577','1000,1573'); flex('wall-t1a918.1','995,1577','995,1577 1000,1573')
flex('floor-5','956,1587 981,1587','956,1587 964,1588 973,1586 981,1587'); flex('wall-t1a918.1','956,1587 981,1587','956,1587 964,1588 973,1586 981,1587')
P=[re.findall(r'\d+,\d+',re.search(r' d="([^"]*)"',el(i))[1]) for i in('wall-t1a918.3','wall-t1a918.2','wall-t1a918.1')]
assert P[0][-1]==P[1][0] and P[1][-1]==P[2][0]
setd('wall-t1a918.3','M'+' L'.join(P[0]+P[1][1:]+P[2][1:]))
s=s.replace(el('wall-t1a918.1')+'\n','').replace(el('wall-t1a918.2')+'\n','').replace('id="wall-t1a918.3"','id="wall-t1a918"')
# F001 coast
g=np.asarray(Image.open('gamemap.webp').convert('L').resize((2048,2048),Image.BICUBIC)).astype(float)
g=nd.shift(g,(2,-2),order=1,mode='nearest')      # data (u,v) = game map (u+2,v-2)
dark=nd.gaussian_filter(g,14)-nd.gaussian_filter(g,1.0)
dark=np.clip(dark,0,None); nm=dark/np.maximum(nd.maximum_filter(dark,15),4)
cost=np.clip(1-nm,0,1)**2+.012
def trace(i,rad=13):
    c=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',re.search(r' d="([^"]*)"',el(i))[1])]
    m=np.ones((2048,2048),bool)
    for x,y in LineString(c).segmentize(.5).coords: m[int(round(y)),int(round(x))]=0
    ok=nd.distance_transform_edt(m)<=rad
    A,B=c[0][::-1],c[-1][::-1]; D={A:0};P={};H=[(0,A)];done=set()
    while H:
        d,p=heapq.heappop(H)
        if p in done: continue
        done.add(p)
        if p==B: break
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                q=(p[0]+dy,p[1]+dx)
                if q==p or not ok[q]: continue
                n=d+cost[q]*(1.414 if dx and dy else 1)
                if n<D.get(q,1e9): D[q]=n;P[q]=p;heapq.heappush(H,(n,q))
    path=[B]
    while path[-1]!=A: path.append(P[path[-1]])
    path=[(x,y) for y,x in path[::-1]]
    raw=np.array(path,float); sm=nd.gaussian_filter1d(raw,1.2,axis=0,mode='nearest')
    def rec(a,b):
        if b-a<4: return []
        v=sm[b]-sm[a]; L=np.hypot(*v)+1e-9; w=sm[a+1:b]-sm[a]; dv=abs(w[:,0]*v[1]-w[:,1]*v[0])/L
        k=a+1+int(dv.argmax())
        if dv.max()<(.9 if L<13 else .25): return []
        return rec(a,k)+[k]+rec(k,b)
    idx=[0]+rec(0,len(sm)-1)+[len(sm)-1]
    n=[c[0]]+[tuple(int(round(t)) for t in sm[k]) for k in idx[1:-1]]+[c[-1]]
    n=[p for j,p in enumerate(n) if j==0 or p!=n[j-1]]
    if i=='wall-54': n=[p for p in n if p[0]<1562 and p[1]<1847]+[(1570,1847),(1583,1849),(1596,1852)]
    if i=='wall-53': n=[(547,1315)]+[p for p in n if p[1]>1321]
    q=[n[0]]; sg=1
    for a,b in zip(n,n[1:]):
        l=np.hypot(b[0]-a[0],b[1]-a[1]); k=int(np.ceil(l/11)) if l>15 else 1
        for t in range(1,k):
            sg=-sg; f=t/k+(.08*sg); q.append((int(round(a[0]+(b[0]-a[0])*f-sg*(b[1]-a[1])/l)),int(round(a[1]+(b[1]-a[1])*f+sg*(b[0]-a[0])/l))))
        q.append(b)
    n=q
    L=[np.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(n,n[1:])]
    print(i,len(c),'->',len(n),'longest',sorted(((round(l),a) for l,a in zip(L,n)),reverse=True)[:8])
    setd(i,'M'+' L'.join(f'{x},{y}' for x,y in n))
for i in('wall-52','wall-53','wall-54'): trace(i)
open('out/drawing.svg','w').write(s)
