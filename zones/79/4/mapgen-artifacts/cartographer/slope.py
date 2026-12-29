# slope and contour picture of the island trim, 4 image px per map px
import json, numpy as np
from PIL import Image, ImageDraw
x0,y0,x1,y1=860,730,1240,1156
Z=4
a=np.array(Image.open('heightmap.island.webp').crop((x0*4,y0*4,x1*4,y1*4)).convert('RGBA')).astype(float)
h=-16.45+a[...,0]*73.8/255
ok=a[...,3]>0
# take out tree speckle: running minimum, then median-like maximum
from PIL import ImageFilter
im=Image.fromarray(a[...,0].astype('uint8')).filter(ImageFilter.MedianFilter(9))
s=np.array(im).astype(float)*73.8/255-16.45
gy,gx=np.gradient(s, 1/3.2)
g=np.hypot(gx,gy)
deg=np.degrees(np.arctan(g))
base=np.clip((s+9)/40,0,1)*150+70
rgb=np.stack([base]*3,-1)
rgb[deg>35]=[250,190,80]; rgb[deg>50]=[210,40,30]
rgb[~ok]=[255,255,255]
img=Image.fromarray(rgb.astype('uint8')); d=ImageDraw.Draw(img)
for x in range(864,x1,16):
  d.line([((x-x0)*4,0),((x-x0)*4,img.height)],fill=(90,120,200) if x%64==0 else (150,165,200)); d.text(((x-x0)*4+2,1),str(x),fill=(0,0,160))
for y in range(736,y1,16):
  d.line([(0,(y-y0)*4),(img.width,(y-y0)*4)],fill=(90,120,200) if y%64==0 else (150,165,200)); d.text((1,(y-y0)*4+1),str(y),fill=(0,0,160))
for f in json.load(open('walkable.geojson'))['features']:
  for r in f['geometry']['coordinates']:
    d.line([((x-x0)*4,(y-y0)*4) for x,y in r]+[((r[0][0]-x0)*4,(r[0][1]-y0)*4)],fill=(0,130,40),width=2)
for x in range(872,x1,16):
  for y in range(744,y1,16):
    if ok[(y-y0)*4,(x-x0)*4]: d.text(((x-x0)*4-8,(y-y0)*4-5),f'{s[(y-y0)*4,(x-x0)*4]:.0f}',fill=(0,0,0))
img.save('scratch/slope.png'); print(img.size)
