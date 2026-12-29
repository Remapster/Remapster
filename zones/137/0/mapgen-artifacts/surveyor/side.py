import sys
from PIL import Image
a=Image.open('gamemap.webp').convert('RGB').crop((110,140,350,345)).resize((1440,1230),3)
from PIL import ImageOps
a=ImageOps.autocontrast(a.convert('L')).convert('RGB')
import json
from PIL import ImageDraw
d=ImageDraw.Draw(a)
g=json.load(open('walkable.geojson'))
def rings(c,t):
    return c if t=='Polygon' else [r for p in c for r in p]
for f in g['features']:
    p=f['properties']
    for r in rings(f['geometry']['coordinates'],f['geometry']['type']):
        d.line([((x-110)*6,(y-140)*6) for x,y,*_ in r],fill=(230,0,60) if p.get('reached',True) else (0,120,255),width=2)
print(g['features'][0]['properties'])
a.save('views/overlay.png')
