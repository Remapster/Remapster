# crack mask + walkable outline + ruler, at 4 px per map px
import json,sys,numpy as np
from PIL import Image,ImageDraw
x0,y0,x1,y1,z=map(int,sys.argv[1:6]);out=sys.argv[6]
im=Image.open('scratch/cr_full.png').crop(((x0-500)*4,(y0-480)*4,(x1-500)*4,(y1-480)*4)).resize(((x1-x0)*z,(y1-y0)*z),0)
d=ImageDraw.Draw(im)
g=json.load(open('walkable.geojson'))
for f in g['features']:
  if f['properties']['level']: continue
  for r in f['geometry']['coordinates']:
    d.line([((a-x0)*z,(b-y0)*z) for a,b in r],fill=(0,140,0),width=2)
for x in range(x0//20*20,x1,20):
  d.line([((x-x0)*z,0),((x-x0)*z,im.size[1])],fill=(170,170,255) if x%100 else (80,80,255)); d.text(((x-x0)*z+2,2),str(x),fill='blue')
for y in range(y0//20*20,y1,20):
  d.line([(0,(y-y0)*z),(im.size[0],(y-y0)*z)],fill=(170,170,255) if y%100 else (80,80,255)); d.text((2,(y-y0)*z+2),str(y),fill='blue')
im.save(out)
