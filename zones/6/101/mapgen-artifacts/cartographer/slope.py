import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape
im=Image.open('heightmap.arena.webp');a=np.array(im).astype(float);print(im.mode,a.shape,[ (a[...,i].min(),a[...,i].max()) for i in range(a.shape[2])])
h=a[...,0]*44.7/255-16.65; ok=a[...,3]>0
r=[f for f in json.load(open('reachable.geojson'))['features']]
w=[f for f in json.load(open('walkable.geojson'))['features']]
def mask(fs):
  m=Image.new('L',(2048,2048));d=ImageDraw.Draw(m)
  for f in fs:
    g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
      d.polygon([tuple(q) for q in p[0]],fill=1)
      for q in p[1:]: d.polygon([tuple(z) for z in q],fill=0)
  return np.array(m)>0
R=mask([f for f in r if f['properties'].get('by')=='foot' or 'by' in f['properties']]);W=mask(w)
U=W&~nd.binary_dilation(R,iterations=2)
hs=nd.gaussian_filter(h,1.2)
gy,gx=np.gradient(hs);s=np.degrees(np.arctan(np.hypot(gx,gy)*9.6))
c=np.zeros((2048,2048,3),np.uint8)+255
for lo,hi,col in((0,20,(225,235,225)),(20,30,(170,210,170)),(30,38,(240,220,90)),(38,45,(250,150,40)),(45,91,(200,20,20))): c[(s>=lo)&(s<hi)&ok]=col
c[~ok]=255
e=R^nd.binary_erosion(R); c[e]=(0,0,220)
i=Image.fromarray(c).crop((920,1200,1440,1700)).resize((1560,1500),0);d=ImageDraw.Draw(i)
i.save('scratch/slope2.png')
for x in range(950,1440,50): d.text(((x-920)*3,2),str(x),fill=0);d.line([((x-920)*3,0),((x-920)*3,1500)],fill=(200,200,200))
for y in range(1200,1700,50): d.text((2,(y-1200)*3),str(y),fill=0);d.line([(0,(y-1200)*3),(1560,(y-1200)*3)],fill=(200,200,200))
i.save('scratch/slope2.png')
j=Image.fromarray(c).crop((540,360,1500,1000));j.crop((440,0,700,320)).resize((1040,1280),0).save('scratch/slope3.png')
