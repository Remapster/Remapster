# upper floor pieces from walkable.geojson that lie outside my box ops, grouped by height over the floor
import json,collections
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'])
rows=[]
for f in g['features']:
    p=f['properties']
    if p.get('level',0)<1: continue
    c=[q for r in (f['geometry']['coordinates'] if f['geometry']['type']=='Polygon' else sum(f['geometry']['coordinates'],[])) for q in r]
    rows.append((p,[round(min(q[0] for q in c),1),round(min(q[1] for q in c),1),round(max(q[0] for q in c),1),round(max(q[1] for q in c),1)]))
print(len(rows)); 
