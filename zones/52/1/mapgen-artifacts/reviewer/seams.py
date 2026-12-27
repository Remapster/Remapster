import json
src=open('scratch/drops.py').read().split("for l in open(")[0]; exec(src)
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'}, g['features'][0]['properties'])
hit={}
for f in g['features']:
    c=f['geometry']['coordinates']; t=f['geometry']['type']
    for poly in ([c] if t=='Polygon' else c if t=='MultiPolygon' else []):
        for r in poly:
            for p in r:
                x,y=p[:2]
                for k,v in P.items():
                    if ins(x,y,v) and dist(x,y)>6: hit.setdefault((k,int(x//16*16),int(y//16*16)),[]).append((round(x),round(y)))
for k,v in sorted(hit.items()): print(k,len(v),v[:4])
