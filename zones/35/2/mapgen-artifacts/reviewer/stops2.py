import json,collections
from PIL import Image
d=json.load(open('stops.geojson'))
print(d['features'][0]['properties'])
print(collections.Counter(str(f['properties'].get('beyond')) for f in d['features']))
for f in d['features']:
    p=f['properties'];g=f['geometry']['coordinates']
    while isinstance(g[0][0],list): g=g[0]
    x=[q[0] for q in g];y=[q[1] for q in g]
    if 790<min(x)<1260 and p.get('beyond')in('ground','unreached'): print(round(min(x)),round(min(y)),round(max(x)),round(max(y)),p.get('beyond'),p.get('from'))
im=Image.open('stops.png');print(im.size)
s=im.size[0]/2048
im.convert('RGB').crop([int(v*s) for v in (780,820,1270,1360)]).resize((1470,1620),0).save('scratch/stops.png')
