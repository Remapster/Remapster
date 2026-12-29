import json,sys
from PIL import Image,ImageDraw
g=json.load(open('walkable.geojson'))
x0,y0,x1,y1,z=map(int,sys.argv[1:6])
im=Image.new('RGB',((x1-x0)*z,(y1-y0)*z),'white');d=ImageDraw.Draw(im)
def T(r): return [((x-x0)*z,(y-y0)*z) for x,y in [p[:2] for p in r]]
c=g['features'][0]['geometry']['coordinates']
d.polygon(T(c[0]),fill='#bfe0bf',outline='green')
for h in c[1:]: d.polygon(T(h),fill='#ff8888',outline='red')
for x in range(x0-x0%10+10,x1,10):
  d.line([((x-x0)*z,0),((x-x0)*z,im.height)],fill='#ddd' if x%50 else '#88f'); d.text(((x-x0)*z+1,0),str(x),fill='black')
for y in range(y0-y0%10+10,y1,10):
  d.line([(0,(y-y0)*z),(im.width,(y-y0)*z)],fill='#ddd' if y%50 else '#88f'); d.text((0,(y-y0)*z),str(y),fill='black')
im.save(sys.argv[6])
