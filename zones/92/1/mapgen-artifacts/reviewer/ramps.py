import sys,re,math
sys.path.insert(0,'.')
import numpy as np, measure
f,k,o=measure.heights('fort',0,0,2048,2048)
def H(x,y):
    i,j=int(y*k),int(x*k); return f[i,j]
s=open('drawing.svg').read()
for m in re.finditer(r'<path id="(wall-\d+)" class="rm-s-wall"[^>]* d="([^"]+)"',s):
    n=m[1]
    if n in('wall-25','wall-26','wall-27'): continue
    P=[tuple(map(float,p)) for p in re.findall(r'[ML ]*(-?[\d.]+),(-?[\d.]+)',m[2])]
    if m[2].strip().endswith('Z'): P.append(P[0])
    run=[]
    def flush():
        if len(run)>=5: print(n,len(run),'px',run[0],run[-1])
        run.clear()
    for a,b in zip(P,P[1:]):
        L=math.dist(a,b)
        if L==0: continue
        for t in np.arange(0,L,1):
            x=a[0]+(b[0]-a[0])*t/L;y=a[1]+(b[1]-a[1])*t/L
            best=9
            for ang in range(0,180,15):
                dx,dy=math.cos(math.radians(ang)),math.sin(math.radians(ang))
                p=np.array([H(x+dx*d,y+dy*d) for d in np.arange(-11,11.01,.5)])
                if abs(np.nanmax(p)-np.nanmin(p))<2.8 or np.isnan(p).any() or np.nanmax(p)>4.5 or abs(p[0]-p[-1])<2.6: continue
                best=min(best,np.abs(p[3:]-p[:-3]).max())
            if best<0.95: run.append((round(x),round(y),round(float(best),2)))
            else: flush()
    flush()
