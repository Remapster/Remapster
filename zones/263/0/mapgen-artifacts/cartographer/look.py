import json
d=json.load(open('walkable.geojson'))
print({k:(v if len(str(v))<300 else '...') for k,v in d.items() if k!='features'})
for f in d['features']:
    g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    print(f['properties'],g['type'],len(ps))
    for p in sorted(ps,key=lambda p:-len(p[0]))[:4]: print('  ',len(p[0]),'holes',len(p)-1,p[0][:2])
