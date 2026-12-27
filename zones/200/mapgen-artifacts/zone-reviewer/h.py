import json
for m in ['1','2','3','14','16']:
    d=json.load(open('maps/%s/walkable.geojson'%m)); print(m,{k:v for k,v in d.items() if k!='features'}.__repr__()[:600])
    for f in d['features'][:60]: print('  ',f['properties'], f['geometry']['type'], len(str(f['geometry'])))
