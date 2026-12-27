import json,collections
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
F=d['features']
print(len(F),collections.Counter(tuple(sorted(f['properties'])) for f in F).most_common(4)); print(F[0]['properties'])
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for name,(a,b,c,e) in {'castle':(108,230,140,242),'tunnel':(182,208,202,216),'road':(322,286,364,306)}.items():
    print('==',name)
    for f in F:
        P=list(pts(f['geometry']['coordinates'])); q=[p for p in P if a<=p[0]<=c and b<=p[1]<=e]
        if q: print({k:v for k,v in f['properties'].items()}, 'in box',len(q),[round(min(p[0] for p in q),2),round(min(p[1] for p in q),2),round(max(p[0] for p in q),2),round(max(p[1] for p in q),2)])
