import sys,math;sys.path.insert(0,'scratch')
from base import *
a=np.asarray(Image.open('heightmap.plateau.webp'))[:,:,0].astype(float)*.6059-80.5
def steep(x,y,nx,ny):
    t=np.arange(-5,5.01,.25); v=np.array([a[int((y+ny*k)*4),int((x+nx*k)*4)] for k in t])
    return np.abs(v[4:]-v[:-4]).max()   # drop within 1 px = 1.25 yalm
for e,s in lines('out/drawing.svg'):
    if e.getparent().get('id')!='ledges': continue
    l=LineString(s);r=[]
    for d in np.arange(0,l.length,1):
        p=l.interpolate(d);q=l.interpolate(min(l.length,d+1.5));p0=l.interpolate(max(0,d-1.5));L=math.dist(p0.coords[0],q.coords[0]) or 1
        nx,ny=-(q.y-p0.y)/L,(q.x-p0.x)/L
        r.append((d,round(p.x),round(p.y),steep(p.x,p.y,nx,ny)))
    run=[]
    def out():
        if len(run)>=3: print(e.get('id'),'soft %d px (%d,%d)-(%d,%d) max %.1f'%(len(run),*run[0][1:3],*run[-1][1:3],max(x[3] for x in run)))
    for x in r:
        if x[3]<3.2: run.append(x)
        else: out();run=[]
    out()
