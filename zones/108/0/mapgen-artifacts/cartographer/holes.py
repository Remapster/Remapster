import json
from shapely.geometry import shape,Polygon
g=json.load(open('walkable.geojson'))
fs=g['features'];print(len(fs),fs[0]['properties'])
for f in fs:
    s=shape(f['geometry']); 
    for p in (s.geoms if s.geom_type=='MultiPolygon' else [s]):
        if p.area<2000: continue
        print('piece',p.area,p.bounds)
        for r in p.interiors:
            q=Polygon(r)
            if q.area>9: print('  hole px2 %.0f yalm2 %.0f'%(q.area,q.area/.64),[round(x) for x in q.bounds])
