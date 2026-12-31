import json
from PIL import Image,ImageDraw
im=Image.new('RGB',(540*3,340*3),'white');d=ImageDraw.Draw(im,'RGBA')
T=lambda r:[((x-770)*3,(y-1000)*3) for x,y in r]
for f,col in(('walkable',(255,80,80,90)),('reachable',(0,120,255,90))):
  for x in json.load(open(f+'.geojson'))['features']:
    g=x['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
      d.polygon(T(p[0]),fill=col,outline=col[:3]+(255,))
      for h in p[1:]: d.polygon(T(h),fill=(255,255,255,200),outline=(0,0,0,255))
im.save('scratch/reach.png')
