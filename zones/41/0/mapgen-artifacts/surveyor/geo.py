import json
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
from collections import Counter
fs=g['features']
def bb(c,o):
    if isinstance(c[0],(int,float)): o.append(c[:2])
    else:
        for x in c: bb(x,o)
for f in fs:
    o=[];bb(f['geometry']['coordinates'],o)
    xs=[p[0] for p in o];ys=[p[1] for p in o]
    print({k:(v if len(str(v))<120 else str(v)[:120]) for k,v in f['properties'].items()},[round(z,1) for z in(min(xs),min(ys),max(xs),max(ys))])
