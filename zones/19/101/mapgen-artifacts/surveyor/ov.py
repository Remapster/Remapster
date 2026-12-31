import json
from PIL import Image, ImageDraw
im=Image.open('views/arena-tex-80-80-350.png').convert('RGB')
# picture: u80->x34, 350 mu = 1200 px
s=1200/350; f=lambda p:(34+(p[0]-80)*s,34+(p[1]-80)*s)
d=ImageDraw.Draw(im); g=json.load(open('walkable.geojson'))
for ft in g['features']:
    print({k:v for k,v in ft['properties'].items()}, ft['geometry']['type'])
    geo=ft['geometry']; ps=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
    if geo['type'] not in('Polygon','MultiPolygon'): continue
    col=(255,0,0) if ft['properties'].get('reached',True) else (0,0,255)
    for p in ps:
        for r in p: d.line([f(q) for q in r],fill=col,width=2)
im.save('scratch/ov.png')
