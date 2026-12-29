import re,math
s=open('drawing.svg').read(); segs=[]
for d in re.findall(r'id="wall-\d+"[^>]* d="([^"]+)"',s):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
    segs+=list(zip(p,p[1:]))
    if 'Z' in d: segs.append((p[-1],p[0]))
def dist(x,y):
    m=99
    for (a,b),(c,e) in segs:
        t=max(0,min(1,((x-a)*(c-a)+(y-b)*(e-b))/((c-a)**2+(e-b)**2)))
        m=min(m,math.hypot(x-a-t*(c-a),y-b-t*(e-b)))
    return m
for n,x,y,sd in [("nw",987,1035,4),("n",1051,1098,4),("ne",1178,1098,4),("sw",987,1226,4),("se",1195,1286,4),("east-hall",1198,1193,7)]:
    c=sorted(((dist(x+i,y+j),-math.hypot(i,j),x+i,y+j) for i in range(-sd,sd+1) for j in range(-sd,sd+1) if math.hypot(i,j)<=sd),reverse=True)
    print(n,'true',round(dist(x,y),1),[(round(q[0],1),q[2],q[3]) for q in c[:4]])
