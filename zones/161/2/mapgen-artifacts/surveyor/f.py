import json
# untargeted-looking pieces: show the rings of the bigger ones
g=json.load(open('walkable.geojson'))
for f in g['features']:
    p=f['properties']
    if p.get('kind')=='walkable' and p['piece'] in (195,151,211,1057,22,157,135,19,36,521,182,1025):
        c=f['geometry']['coordinates']; polys=c if f['geometry']['type']=='MultiPolygon' else [c]
        print(p,len(polys),[[ (round(x,1),round(y,1)) for x,y in q[0]][:14] for q in polys][:3])
