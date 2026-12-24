import json
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
fs=g['features'];print(len(fs))
rows=[]
for f in fs:
    s=shape(f['geometry']);rows.append((s.area,s.bounds,f['properties'],s.geom_type,len(getattr(s,'interiors',[]))))
rows.sort(key=lambda r:-r[0])
for r in rows[:14]:print(round(r[0]),[round(x) for x in r[1]],r[2],r[3],r[4])
s=max((shape(f['geometry']) for f in fs),key=lambda s:s.area)
from shapely.geometry import Polygon
if s.geom_type=='Polygon':
    h=sorted((Polygon(i) for i in s.interiors),key=lambda p:-p.area)
    for p in h[:60]:print(round(p.area),[round(x) for x in p.bounds])
    print(sum(p.area>50 for p in h),len(s.exterior.coords))
