import json,collections
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'})
c=collections.Counter()
rows=[]
for f in d['features']:
    p=f['properties']; c[p.get('kind')]+=1
    if p.get('kind')=='drop':
        g=f['geometry']['coordinates']
        while isinstance(g[0][0],list): g=g[0]
        rows.append((len(g),g[0],g[-1],p))
print(c)
for r in rows[:60]: print(r)
