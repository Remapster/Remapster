# own flood over the full-size height map: can anybody get onto the strip outside reachable?
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('scratch/strip.py').read())
import numpy as np, math
from PIL import Image,ImageDraw
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
a=np.array(Image.open('heightmap.L0.webp').convert('RGBA'))[2160:6560,2160:6240].astype(float)
H=a[...,0]/255*20.684-6.994;ok=a[...,3]>127
def ras(G):
    im=Image.new('1',(H.shape[1],H.shape[0]))
    d=ImageDraw.Draw(im)
    for p in (G.geoms if hasattr(G,'geoms') else [G]):
        d.polygon([(x*4-2160,y*4-2160) for x,y in p.exterior.coords],fill=1)
        for i in p.interiors:d.polygon([(x*4-2160,y*4-2160) for x,y in i.coords],fill=0)
    return np.array(im)
Rm=ras(R);Fm=ras(F);S=Fm&~Rm&ok
print('strip yalm2',S.sum()*.3125**2,'heights pct',np.percentile(H[S],[5,25,50,75,95]))
for deg in(35,40,45,50,55,60):
    lim=math.tan(math.radians(deg))*.3125+.09
    cur=Rm&ok&(H<1.5); cur&=True
    seed=np.zeros_like(cur);seed[int(1100*4-2160),int(950*4-2160)]=1
    lab,n=nd.label(ok)
    reach=seed.copy();
    import collections
    q=collections.deque([tuple(x) for x in np.argwhere(seed)])
    Hh=H;okk=ok;nr,nc=H.shape
    while q:
        y,x=q.popleft();z=Hh[y,x]
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            yy=y+dy;xx=x+dx
            if 0<=yy<nr and 0<=xx<nc and okk[yy,xx] and not reach[yy,xx] and abs(Hh[yy,xx]-z)<=lim:
                reach[yy,xx]=1;q.append((yy,xx))
    print(deg,'reach share of R',round((reach&Rm).sum()/(Rm&ok).sum(),3),'of strip',round((reach&S).sum()/S.sum(),3))
    np.save(f'scratch/f{deg}.npy',reach)
