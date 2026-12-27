import json
from shapely.geometry import shape,Point
d=json.load(open('walkable.geojson'))
print(len(d['features']),d['features'][0]['properties'])
for name,c in dict(N=(891,576),E=(1536,827),W=(512,1093),SW=(901,1536),SE=(1413,1536)).items():
    print(name)
    for f in d['features']:
        g=shape(f['geometry'])
        if g.intersects(Point(*c).buffer(20)):
            i=g.intersection(Point(*c).buffer(20))
            print({k:v for k,v in f['properties'].items() if len(str(v))<60},round(i.area),'has centre',g.contains(Point(*c)))
