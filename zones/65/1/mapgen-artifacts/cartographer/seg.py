import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
v=np.array(Image.open('heightmap.fort.webp'))
val=v[...,3]>0; h=-29+v[...,0]*.3369
hh=np.where(val,h,-40)
rng=N.maximum_filter(hh,3)-N.minimum_filter(hh,3)
f=json.load(open('walkable.geojson'))['features']
def mask(lv):
    m=Image.new('L',(4096,4096));d=ImageDraw.Draw(m)
    for x in f:
        if x['properties']['level'] not in lv: continue
        r=x['geometry']['coordinates']
        t=Image.new('L',(4096,4096));e=ImageDraw.Draw(t)
        for i,q in enumerate(r): e.polygon([(a*2,b*2) for a,b in q],fill=0 if i else 255)
        m.paste(255,mask=t)
    return np.array(m)>0
W=mask((0,1,2))
p=val&(rng<1.0)&N.binary_dilation(W,iterations=2)
l,n=N.label(p)
s=np.bincount(l.ravel());s[0]=0
o=np.argsort(-s)[:45]
c=N.center_of_mass(p,l,o)
for i,q in zip(o,c):
    m=l==i;ys,xs=np.where(m);print(i,round(s[i]*.0977),'yalm2 h',round(np.median(h[m]),1),'box',xs.min()//2,ys.min()//2,xs.max()//2,ys.max()//2,'c',round(q[1]/2),round(q[0]/2))
np.savez_compressed('scratch/seg.npz',l=l,W=W,h=h,val=val,rng=rng)
rs=np.random.RandomState(3);pal=rs.randint(70,255,(n+1,3)).astype('u1')
im=pal[l];im[l==0]=0;im[~val]=255
im[(l==0)&W]=[200,0,0]
Image.fromarray(im).save('scratch/seg.png')
