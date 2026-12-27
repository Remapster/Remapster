import json
from shapely.geometry import shape,Point
g=json.load(open('walkable.geojson'))
P=dict(pit1=(992,928),pit1rim=(980,928),pit2=(1120,992),pit3=(1056,1120),shaft=(1030,1024),lift=(1056,864),scrap=(1040,906),corner=(970,906),bend=(810,1280))
for n,p in P.items():
    print(n,[{k:v for k,v in f['properties'].items() if k!='name'} for f in g['features'] if shape(f['geometry']).contains(Point(p))])
