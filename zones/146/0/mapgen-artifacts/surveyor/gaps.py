# steepest step across each narrow gap between the canyon floor and a cliff ledge (yalm, degrees)
import json,re,math,subprocess
from shapely.geometry import shape
from shapely.ops import nearest_points
fs=[(f['properties'],shape(f['geometry'])) for f in json.load(open('walkable.geojson'))['features']]
m=max(fs,key=lambda x:x[1].area)[1]
T=[]
for p,s in fs:
    if p['level'] or s is m or p['h'][0]>132: continue
    b=s.exterior; c=[]
    for i in range(int(b.length/2)):
        q=b.interpolate(i*2); a,_=nearest_points(m,q)
        c.append((a.distance(q),a,q))
    c.sort(key=lambda x:x[0])
    for d,a,q in c[:8]:
        ux,uy=(q.x-a.x)/d,(q.y-a.y)/d
        n=int((d+2)/.5)+1
        T.append((p['piece'],d,[(round(a.x+ux*(-1+.5*k),2),round(a.y+uy*(-1+.5*k),2)) for k in range(n)]))
pts=[x for t in T for x in t[2]]; print(len(pts),'points',flush=True)
out=subprocess.run(['./mg','extract','probe','146/0','--trim','ground','--at']+[str(v) for p in pts for v in p],capture_output=True,text=True).stdout
H=[float(x) for x in re.findall(r'^[\d.]+ [\d.]+ \|.*\| h ([\d.]+)',out,re.M)]
print(len(H),'heights')
k=0;best={}
for pc,d,ps in T:
    h=H[k:k+len(ps)];k+=len(ps)
    st=max(math.degrees(math.atan((h[i+1]-h[i])/(.5/3))) for i in range(len(h)-1))
    ang=max(math.degrees(math.atan((h[i+3]-h[i])/(1.5/3))) for i in range(len(h)-3))
    r=(round(ang),round(st),round(h[-1]-h[0],2),round(d/3,2),ps[0])
    if pc not in best or r<best[pc]: best[pc]=r
for pc,r in best.items(): print('piece',pc,'gentlest gap: over 0.5 yalm %d deg, steepest %d deg, rise %.2f, gap %.2f yalm at %s'%r)
