import json,sys
from shapely.geometry import shape,box
d=json.load(open('walkable.geojson'))
print(d['features'][0]['properties'])
for n,b in {'1170':(337.8,201.3,341.5,210.3),'1172':(339,209,344.3,217.7),'1174':(366.8,265.4,371.7,273.4),'1166':(339.6,323.8,347,331.2),'2057':(355.4,238,360.7,246.4),'2060':(355.5,291.6,360.9,299.1)}.items():
    B=box(*b)
    for f in d['features']:
        a=shape(f['geometry']).buffer(0).intersection(B).area
        if a>.5: print(n,round(a,1),'of',round(B.area,1),{k:v for k,v in f['properties'].items() if k in('level','kind','h','reached','layer')})
