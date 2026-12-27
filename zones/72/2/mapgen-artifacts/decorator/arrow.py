import math,re
sh="M7.7 24.7 L14.0 22.9 L20.4 21.3 L26.8 19.9 L33.3 18.8 L39.8 17.8 L46.3 17.1 L52.9 16.7 L59.5 16.5 L66.2 16.6 L72.9 16.9 L79.6 17.4 L86.3 18.1 L104 24 L80 9.5 L76.5 30.5 L85.7 22.7 L79.1 22.0 L72.6 21.5 L66.1 21.2 L59.6 21.1 L53.1 21.3 L46.7 21.6 L40.2 22.0 L33.8 22.7 L27.4 23.5 L21.1 24.5 L14.7 25.8 L8.3 27.3"
n=list(map(float,re.findall(r'[\d.]+',sh)));P=[(n[i]-44,n[i+1]-21) for i in range(0,len(n),2)]
for a,b in(((104,24),(80,9.5)),((104,24),(76.5,30.5)),((80,9.5),(83,19.5)),((83,19.5),(76.5,30.5))):
    P+=[(a[0]+(b[0]-a[0])*t/8-44,a[1]+(b[1]-a[1])*t/8-21) for t in range(9)]
# obstacles as sampled points with half stroke width
O=[]
def seg(a,b,w):
    k=max(1,int(math.dist(a,b)/1.5))
    O.extend((a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k,w) for i in range(k+1))
def poly(p,w):
    for a,b in zip(p,p[1:]): seg(a,b,w)
def bez(p,w):
    q=[tuple(sum(c*v[j] for c,v in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),p)) for j in(0,1)) for t in [i/20 for i in range(21)]];poly(q,w)
poly([(971,932),(971,907),(961,897)],1.5);poly([(1087,897),(1077,907),(1077,932)],1.5)
bez([(961,897),(978,881),(1000,871),(1024,871)],1.5);bez([(1024,871),(1048,871),(1070,881),(1087,897)],1.5)
poly([(993,920),(993,923),(996,925),(999,923),(999,920),(996,918),(993,920)],1.5)
poly([(1052,918),(1049,920),(1049,923),(1052,925),(1055,923),(1055,920),(1052,918)],1.5)
poly([(1005,932),(1005,921)]+[(1024-19*math.cos(math.pi*i/20),921-19*math.sin(math.pi*i/20)) for i in range(21)]+[(1043,932)],1.5)
for x,y in((1014,913),(972,940),(1056,940)): poly([(x,y),(x+20,y),(x+20,y+20),(x,y+20),(x,y)],1)
for x,y in((1005,974),(1043,974),(1005,1010),(1043,1010)): poly([(x+6*math.cos(i*math.pi/12),y+6*math.sin(i*math.pi/12)) for i in range(25)],1)
def clear(X,Y,d,best):
    c,s=math.cos(math.radians(d)),math.sin(math.radians(d));m=99
    for x,y in P:
        u,v=X+x*c-y*s,Y+x*s+y*c
        for a,b,w in O:
            q=math.hypot(u-a,v-b)-w
            if q<m:
                m=q
                if m<=best:return m
    return m
for name,xs,ds in(('west',range(988,1022),range(-150,-90,2)),('east',range(1026,1062),range(-90,-28,2))):
    best=(0,)
    for d in ds:
        for X in xs:
            for Y in range(932,966):
                # must have the tip in the court
                t=Y+60*math.sin(math.radians(d))+3*math.cos(math.radians(d))
                if t>912: continue
                m=clear(X,Y,d,best[0])
                if m>best[0]: best=(m,X,Y,d,t)
    print(name,best)
