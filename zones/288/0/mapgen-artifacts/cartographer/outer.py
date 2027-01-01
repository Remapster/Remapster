import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/prof.py').read())
# last valid heights going outward from 3px inside to the outermost valid sample
g=[]
for r in A[m]:
    v=r[1:];i=[k for k in range(0,24) if not np.isnan(v[k])]
    if not i: continue
    k=i[0];  # outermost
    g.append((-6+k*.5, v[k], v[k]-v[min(k+4,59)], v[k]-v[min(k+8,59)]))
g=np.array(g);print('outermost t',np.percentile(g[:,0],[10,50,90]),'height',np.percentile(g[:,1],[10,25,50,75,90]),'rise in last 2.5y',np.nanpercentile(g[:,2],[10,25,50,75,90]),'last 5y',np.nanpercentile(g[:,3],[10,25,50,75,90]))
w=A[m][:,0];print('width share <=10px',(w<=10).mean(),'width<=5',(A[:,0]<=5).mean())
# way widths: reach region opening
for d in(1,1.5,2,2.5,3,4,5):
    e=R.buffer(-d); parts=[p for p in (e.geoms if hasattr(e,'geoms') else [e]) if p.area>150]; print('R erode',d,'big parts',len(parts))
