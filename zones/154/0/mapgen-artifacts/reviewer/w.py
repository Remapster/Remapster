import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for p in polys:
        xs=[q[0] for q in p[0]]; ys=[q[1] for q in p[0]]
        print(f.get('id'),f['properties'], 'box',min(xs),min(ys),max(xs),max(ys),'holes',len(p)-1)
        near=[q for q in p[0] if 1150<q[0]<1190 and 985<q[1]<1035]; print('  westbank pts',near)
