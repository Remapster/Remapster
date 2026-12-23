import json,numpy as np
from PIL import Image
for m in (1,2):
    j=json.load(open(f'maps/{m}/heightmap.cave.json'));im=Image.open(f'maps/{m}/heightmap.cave.webp');print(m,json.dumps(j)[:900],im.size,im.mode)
    g=json.load(open(f'maps/{m}/walkable.geojson'));print({k:v for k,v in g.items() if k!='features'},len(g['features']))
    s={1:1.6,2:3.2}[m]
    for f in g['features']:
        geo=f['geometry'];ps=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
        print(str(f['properties'])[:200],len(ps))
        for p in ps:
            for r in p[1:]:
                a=np.array(r)[:,:2];A=abs(np.sum(a[:-1,0]*a[1:,1]-a[1:,0]*a[:-1,1]))/2
                if A>1: print('  hole raw area',round(A,1),'bbox',a.min(0).round(1),a.max(0).round(1))
