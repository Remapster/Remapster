import json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
def go(name,x0,y0,x1,y1,Z=8):
  p=8
  im=Image.open('heightmap.island.webp').getchannel(0).crop((x0*4-p,y0*4-p,x1*4+p,y1*4+p))
  im=im.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(7))
  h=np.array(im).astype(float)*73.8/255-16.45
  d=np.zeros_like(h)
  d[:,1:-1]=abs(h[:,2:]-h[:,:-2]); e=np.zeros_like(h); e[1:-1]=abs(h[2:]-h[:-2]); d=np.maximum(d,e)[p:-p,p:-p]; h=h[p:-p,p:-p]
  b=np.clip((h+9)/36,0,1)*140+100; rgb=np.stack([b]*3,-1)
  rgb[d>.8]=[240,200,90]; rgb[d>1.1]=[235,110,30]; rgb[d>2]=[190,0,0]
  I=Image.fromarray(rgb.astype('uint8')).resize(((x1-x0)*Z,(y1-y0)*Z),0); D=ImageDraw.Draw(I)
  for x in range(-(-x0//10)*10,x1,10): D.line([((x-x0)*Z,0),((x-x0)*Z,I.height)],fill=(150,170,220)); D.text(((x-x0)*Z+1,0),str(x),fill=(0,0,200))
  for y in range(-(-y0//10)*10,y1,10): D.line([(0,(y-y0)*Z),(I.width,(y-y0)*Z)],fill=(150,170,220)); D.text((0,(y-y0)*Z),str(y),fill=(0,0,200))
  for x in range(-(-x0//10)*10+5,x1,10):
    for y in range(-(-y0//10)*10+5,y1,10): D.text(((x-x0)*Z-6,(y-y0)*Z-5),f'{h[(y-y0)*4,(x-x0)*4]:.0f}',fill=(0,0,0))
  for f in json.load(open('walkable.geojson'))['features']:
    for r in f['geometry']['coordinates']: D.line([((x-x0)*Z,(y-y0)*Z) for x,y in r+[r[0]]],fill=(0,140,50),width=2)
  I.save(f'scratch/st-{name}.png')
go('west',922,860,1000,1062,7)
go('mid',990,832,1092,962,9)
go('south',990,955,1096,1092,9)
go('north',1050,734,1122,862,9)
go('east',1076,895,1214,1030,9)
