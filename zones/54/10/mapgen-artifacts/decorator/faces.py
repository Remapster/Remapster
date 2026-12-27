exec(open('scratch/build.py').read())
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage as nd
S=2
im=Image.new('L',(2048*S,2048*S),0); d=ImageDraw.Draw(im)
def poly(g,v):
    for p in getattr(g,'geoms',[g]):
        if p.is_empty: continue
        d.polygon([(x*S,y*S) for x,y in p.exterior.coords],fill=v)
        for h in p.interiors: d.polygon([(x*S,y*S) for x,y in h.coords],fill=0)
poly(F,1)
for l in lines: d.line([(x*S,y*S) for x,y in l.coords],fill=1,width=4)
a=np.array(im)
lab,n=nd.label(a==0)
sz=np.bincount(lab.ravel())
rng=np.random.RandomState(3); col=rng.randint(60,255,(n+1,3)); col[0]=(30,30,30)
out=col[lab].astype('uint8')
o=Image.fromarray(out[450*S:1620*S,380*S:1620*S]); o.save('scratch/faces.png')
obj=nd.find_objects(lab)
for i in np.argsort(-sz)[:75]:
    if i==0: continue
    ys,xs=obj[i-1]; yy,xx=np.nonzero(lab==i); k=len(yy)//2
    print(i,sz[i]//(S*S),'box',xs.start//S,ys.start//S,xs.stop//S,ys.stop//S,'in',xx[k]//S,yy[k]//S,tuple(col[i]))
