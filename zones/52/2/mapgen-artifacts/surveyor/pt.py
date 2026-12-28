import json
from shapely.geometry import shape,Point,LineString
d=json.load(open('walkable.geojson'))
for f in d['features'][:5]:
    g=shape(f['geometry']);print(f['properties']['piece'],round(g.area,1),len(g.interiors) if g.geom_type=='Polygon' else '')
def at(x,y): return [f['properties']['piece'] for f in d['features'] if shape(f['geometry']).contains(Point(x,y))]
for p in [(262,290),(256,280),(262,300),(270,300),(262,325),(262,338),(245,325),(276,315),(265,270),(290,292),(256,308),(270,285),(240,340),(275,330),(265,316)]:print(p,at(*p))
