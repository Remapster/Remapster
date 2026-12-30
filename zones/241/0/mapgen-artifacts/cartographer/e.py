import json
from shapely.geometry import shape,Point,box
from shapely.ops import unary_union
R=json.load(open('reachable.geojson'));W=json.load(open('walkable.geojson'))
print(R['features'][0]['properties'])
r=[(shape(f['geometry']).buffer(0),f['properties']) for f in R['features']]
w=[(shape(f['geometry']).buffer(0),f['properties']) for f in W['features']]
for n,b in dict(I6=(1125,728,1169,816),J6=(1180,805,1266,821),I8=(1088,940,1123,1021),G9=(906,1195,921,1215),I7=(1125,821,1179,847),lake=(955,712,1050,1016),groveN=(1114,345,1262,490),groveNE=(1305,475,1448,622),groveE=(1305,730,1448,880),groveS=(1170,925,1320,1064)).items():
    B=box(*b); print(n)
    for nm,L in(('reach',r),('walk',w)):
        for g,p in L:
            a=g.intersection(B).area
            if a>40: print('  ',nm,round(a),{k:v for k,v in p.items() if not isinstance(v,(list,dict))})
print('drops on deck edges')
for f in json.load(open('stops.geojson'))['features']:
    g=shape(f['geometry']);p=f['properties']
    if g.intersects(box(916,345,1448,1064)) and p['length']>5: print(p['kind'],p.get('fall'),p.get('h'),p.get('way_back'),p.get('beyond'),p.get('down_to'),[round(v) for v in g.bounds],p['length'])
