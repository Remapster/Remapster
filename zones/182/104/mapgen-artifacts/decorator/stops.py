import json
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    print(p['kind'],p.get('down_to'),p.get('top'),p.get('fall'),p['length'],p.get('beyond'),c[0],c[-1])
d=json.load(open('style/stencils.json'))
print({k:v for k,v in d.items() if k in('tree','tree-bare-2','canopy','tuft')})
