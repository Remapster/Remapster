import json,numpy as np
from PIL import Image
from shapely.geometry import shape,Polygon
Image.MAX_IMAGE_PIXELS=None
a=np.array(Image.open('heightmap.field.webp')); h=-15.95+a[...,0]*.27333
r=np.load('scratch/r46.npy')
g=json.load(open('walkable.geojson')); print(len(g['features']),[f['properties'] for f in g['features'][:2]])
for f in g['features']:
    s=shape(f['geometry'])
    for p in (s.geoms if s.geom_type=='MultiPolygon' else [s]):
        for i in p.interiors:
            q=Polygon(i); c=q.representative_point()
            x,y=int((c.x-560)*4),int((c.y-660)*4)
            if 0<=x<4000 and 0<=y<2680 and q.area<6000:
                b=q.buffer(1.2).exterior; hh=[h[int(b.interpolate(t,True).y*4),int(b.interpolate(t,True).x*4)] for t in np.linspace(0,1,60)]
                m=q.minimum_rotated_rectangle
                fr=np.mean([r[int((b.interpolate(t,True).y-660)*4)%2680,int((b.interpolate(t,True).x-560)*4)%4000] for t in np.linspace(0,1,60)])
                if fr>.5: print([round(v) for v in q.bounds],'a%.0f'%q.area,'h %.1f..%.1f'%(min(hh),max(hh)),'in %.2f'%fr)
