import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/prof.py').read())
# full picture: does the height map trim show the face? fraction nodata in gap (near-vertical), gap width, and height across
import math
out=[]
for s in np.arange(0,L,4):
    p=ring.interpolate(s);q=ring.interpolate(s+1)
    n=(-(q.y-p.y),q.x-p.x)
    if not F.contains(Point(p.x+n[0]*2,p.y+n[1]*2)): n=(-n[0],-n[1])
    ts=np.arange(0,18,.25);v=np.array([h(p.x+n[0]*t,p.y+n[1]*t) for t in ts])
    r=next((t for t in ts if R.contains(Point(p.x+n[0]*t,p.y+n[1]*t))),None)
    if r is None or r<3: out.append((s,p.x,p.y,r,None,None));continue
    # steepest pair of valid samples up to 1.5px apart within 3px of r
    best=(0,0)
    for i in range(len(ts)):
        if abs(ts[i]-r)>3 or np.isnan(v[i]):continue
        for j in range(i+1,min(i+7,len(ts))):
            if np.isnan(v[j]) : continue
            d=v[i]-v[j];
            sl=math.degrees(math.atan2(d,(ts[j]-ts[i])*1.25))
            if d>=.9 and sl>best[0]: best=(sl,d)
    out.append((s,p.x,p.y,r,*best))
st=[o for o in out if o[3] is not None and o[3]>=3]
print('strip samples',len(st),'of',len(out))
b=np.array([o[4] for o in st])
print('slope of rise >=.9y pct',np.percentile(b,[2,5,10,20,30,50,75,95]),'share>=50',(b>=50).mean(),'>=45',(b>=45).mean(), 'none',(b==0).mean())
for o in st:
    if o[4]<45: print([round(float(x),1) for x in o])
