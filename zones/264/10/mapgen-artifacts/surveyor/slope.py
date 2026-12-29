import subprocess,re,heapq,math,json,os
pts=[(x/2,y/2) for x in range(2*184,2*327) for y in range(2*216,2*343)]
g=json.load(open('walkable.geojson'))
from collections import Counter
def inside(x,y,ring):
    c=False
    for (x1,y1),(x2,y2) in zip(ring,ring[1:]):
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1:c=not c
    return c
R=g['features'][0]['geometry']['coordinates']
pts=[p for p in pts if inside(*p,R[0])]
print(len(pts))
H={}
for i in range(0,len(pts),1500):
    a=[str(v) for p in pts[i:i+1500] for v in p]
    r=subprocess.run(['./mg','extract','probe','264/10','--trim','woods','--at',*a],capture_output=True,text=True)
    t=r.stdout
    if os.path.exists('scratch/probe.txt'): t+='\n'+open('scratch/probe.txt').read()
    for m in re.finditer(r'probe 264/10 layer woods at \(([\d.]+), ([\d.]+)\).*?top surface \(as rendered\): h (-?[\d.]+)',t,re.S):
        H[(float(m[1]),float(m[2]))]=float(m[3])
print(len(H))
json.dump([[*k,v] for k,v in H.items()],open('scratch/h.json','w'))
# easiest way up: least steepest step (yalm per yalm) from the paths (h<1) to a top (h>7)
def climb(start):
    d={start:0};q=[(0,start)];pr={}
    while q:
        s,p=heapq.heappop(q)
        if s>d[p]:continue
        if H[p]>7:return s,p
        for dx in(-.5,0,.5):
            for dy in(-.5,0,.5):
                n=(p[0]+dx,p[1]+dy)
                if n==p or n not in H:continue
                st=abs(H[n]-H[p])/(math.hypot(dx,dy)*2.5)
                v=max(s,st)
                if v<d.get(n,9e9):d[n]=v;pr[n]=p;heapq.heappush(q,(v,n))
s,p=climb((240.0,280.0))
print('steepest step on the easiest way up',round(s,2),'=',round(math.degrees(math.atan(s))),'deg, top at',p)
