import json
from PIL import Image,ImageDraw
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB').resize((3840,3840));d=ImageDraw.Draw(im)
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry'];ls=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    for l in ls: d.line([((x-64)*2,(y-64)*2) for x,y,*_ in l],fill=(255,0,0) if f['properties']['kind']=='unseen' else (0,60,255),width=5)
im.crop((600,900,3340,3000)).save('scratch/stops.png')
