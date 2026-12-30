import json,re,math
from shapely.geometry import *
from shapely.ops import unary_union
def load():
    s=open('out/drawing.svg').read(); 
    return [LineString([tuple(map(float,q.split(','))) for q in m[1].split()]) for m in re.finditer(r'<polyline id="[^"]*"[^>]*rm-s-wall(?:_built)?"[^>]*points="([^"]*)"',s)]
h=json.loads(open('scratch/handoff.before.json').read())
t=[e for e in h if e['id']=='path'][0]['text']
p=[tuple(map(int,q)) for q in re.findall(r'(\d{3,4}),(\d{3,4})',t.split('(px):')[1].split('.')[0])]
W=load(); 
print('old crosses',[k for k,w in enumerate(W) if w.crosses(LineString(p))])
l=LineString(p); n=int(l.length//5); P=[l.interpolate(i*l.length/n).coords[0] for i in range(n+1)]
for _ in range(300):
    Q=P[:]
    for i in range(1,len(P)-1):
        x,y=P[i]
        if 1534<y<1562 or y>1600: continue
        fx=fy=0
        for w in W:
            a=Point(x,y); d=w.distance(a)
            if d<7.5:
                q=w.interpolate(w.project(a)); d=d or .01; k=(7.5-d)/d*.25; fx+=(x-q.x)*k; fy+=(y-q.y)*k
        mx,my=(P[i-1][0]+P[i+1][0])/2,(P[i-1][1]+P[i+1][1])/2
        Q[i]=(x+fx*.5+(mx-x)*.12,y+fy*.5+(my-y)*.12)
    P=Q
R=[(round(x),round(y)) for x,y in LineString(P).simplify(.8).coords]
r=LineString(R); print(len(R),'crosses',[k for k,w in enumerate(W) if w.crosses(r)])
bad=[]
for i in range(0,int(r.length),4):
    q=r.interpolate(i); d=min(w.distance(q) for w in W)
    if d<4.8: bad.append((round(q.x),round(q.y),round(d,1)))
print(bad); print(' '.join(f'{x},{y}' for x,y in R))
