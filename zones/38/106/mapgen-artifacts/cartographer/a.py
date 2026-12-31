import json,collections
for f in ['stops','barriers','walkable','reachable']:
    d=json.load(open(f+'.geojson'));print(f,len(d['features']))
    for k in ('about','units','note'): 
        if k in d: print(k,str(d[k])[:600])
    print({k:(v if k!='geometry' else str(v)[:200]) for k,v in d['features'][0].items()})
d=json.load(open('stops.geojson'))
c=collections.Counter()
for x in d['features']:
    p=x['properties'];c[(p.get('kind'),p.get('beyond'),p.get('top'))]+=1
print(c)
