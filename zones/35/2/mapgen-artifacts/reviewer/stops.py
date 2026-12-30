import json,collections
d=json.load(open('stops.geojson'))
fs=d['features'];print(len(fs),{k:v for k,v in d.items() if k!='features'} if len(str({k:v for k,v in d.items() if k!='features'}))<1500 else '')
print(collections.Counter(f['properties'].get('kind') for f in fs))
for f in fs:
    p=f['properties']
    if p.get('kind')=='drop':
        g=f['geometry']['coordinates']
        while isinstance(g[0][0],list): g=g[0]
        print([round(v) for v in g[0][:2]],[round(v) for v in g[-1][:2]],{k:v for k,v in p.items() if k!='kind'})
