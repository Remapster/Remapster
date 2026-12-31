import re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
s=open('drawing.svg').read(); d=re.search(r'id="wall-1".*? d="([^"]+)"',s).group(1)
P=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
m=Image.new('L',(2048,2048));ImageDraw.Draw(m).polygon(P,fill=1);m=np.array(m)>0
im=Image.open('heightmap.arena.webp');print(im.mode,im.size)
a=np.array(im.convert('RGBA').resize((2048,2048),0)).astype(int);print(a[1000,1000],a[640,600],a[1900,300],a[1700,1000])
v=a[...,0]*256+a[...,1]; print('raw',v[1000,1000],v[870,968],v[640,600])
vis=a[...,3]>0
D=nd.distance_transform_edt(~m);Di=nd.distance_transform_edt(m)
gap=m&~vis; print('rim over void px',gap.sum(),'deepest',Di[gap].max() if gap.any() else 0)
near=vis&~m&(D<60)
np.save('scratch/m.npy',m)
flo=np.array([a[1000,1000,:3]])
diff=np.abs(a[...,:3]-flo).sum(-1)
for t in (2,6,12): 
  q=(diff<=t)&~m&vis&(D<60); print(t,q.sum(),D[q].max() if q.any() else 0)
lab,n=nd.label(gap&(Di>8)); 
for i,sl in enumerate(nd.find_objects(lab)): print('void',sl[1].start,sl[0].start,sl[1].stop,sl[0].stop,(lab==i+1).sum())
