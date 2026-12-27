import json
from PIL import Image,ImageDraw
W={int(m['map'].split('/')[1]):m['world_to_px'] for m in json.load(open('round.json'))['maps']}
im=Image.open('maps/2/views/map-64-64-1984-1984-x1.png').convert('RGB');d=ImageDraw.Draw(im)
def rings(g):
    if g['type']=='Polygon': return g['coordinates']
    if g['type']=='MultiPolygon': return [r for p in g['coordinates'] for r in p]
    return []
for m in W:
    if m==2: continue
    dx=W[2]['x'][1]-W[m]['x'][1];dy=W[2]['y'][1]-W[m]['y'][1]
    for f in json.load(open(f'maps/{m}/walkable.geojson'))['features']:
        for r in rings(f['geometry']): d.line([(p[0]+dx-64,p[1]+dy-64) for p in r],fill=(200,0,0),width=2)
im.crop((0,0,1920,1500)).save('scratch/over.png')
