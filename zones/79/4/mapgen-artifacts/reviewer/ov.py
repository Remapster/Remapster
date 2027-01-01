import json
from PIL import Image, ImageDraw
b=Image.open('views/map-936-900-1096-1060-x6.png').convert('RGB')
o=Image.new('RGB',b.size);o.paste(b);d=ImageDraw.Draw(o)
T=lambda p:((p[0]-936)*6,(p[1]-900)*6)
for f in json.load(open('reachable.geojson'))['features']:
    col={'foot':(0,140,0),'drop':(0,60,255)}[f['properties']['by']]
    for r in f['geometry']['coordinates']: d.line([T(p) for p in r],fill=col,width=3)
for f in json.load(open('stops.geojson'))['features']:
    d.line([T(p) for p in f['geometry']['coordinates']],fill=(255,0,0) if f['properties']['kind']=='unseen' else (255,0,255),width=4)
o.save('scratch/ov.png')
