import re
T={'d4a':(457,463),'d4b':(457,492),'d4c':(453,480),'c6':(404,712),'e10':(715,1257),'j7':(1290,888),'j7b':(1297,877),'f7':(812,934),'f7a':(793,918),'crag':(1443,1040),'shard':(1545,1075)}
s=open('out/drawing.svg').read()
def d(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];L=vx*vx+vy*vy or 1
    t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/L))
    q=(a[0]+t*vx,a[1]+t*vy);return ((p[0]-q[0])**2+(p[1]-q[1])**2)**.5,q
for el in re.findall(r'<path[^>]*>',s):
    i=re.search(r'id="([^"]*)"',el)[1];l=re.search(r'data-layer="([^"]*)"',el)[1]
    for sub in re.findall(r'M[^M"]*',re.search(r' d="([^"]*)"',el)[1]):
        P=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',sub)]
        S=list(zip(P,P[1:]+(P[:1] if 'Z' in sub else [])))
        for n,t in T.items():
            if not S: continue
            m=min((d(t,a,b)+(a,b)) for a,b in S)
            if m[0]<16: print(n,i,l,round(m[0],1),[round(v,1) for v in m[1]],m[2],m[3],'hole/sub' if l.startswith('floor') else '')
