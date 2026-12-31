import json,re
from shapely.geometry import Polygon,LineString,shape
d=re.search(r'id="floor-1".*? d="M(.*?) Z"',open('out/drawing.svg').read()).group(1)
p=Polygon([tuple(map(int,a.split(','))) for a in d.split(' L')])
print('valid',p.is_valid,'yalm2',p.area/9.6**2)
ds=[]
for f in json.load(open('stops.geojson'))['features']:
  l=shape(f['geometry']); ds.append((round(p.exterior.distance(l)/9.6,2),round(p.exterior.hausdorff_distance(l)/9.6,1) and p.contains(l),[round(v) for v in l.bounds]))
ds.sort(); print(len(ds),'outside:',[x for x in ds if not x[1]]); print(ds[:4],ds[-3:])
