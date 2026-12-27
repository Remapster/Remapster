import json
from PIL import Image
g=json.load(open('walkable.geojson'))
for f in g['features']:
    p=f['properties']
    if p['level']<1: continue
    c=f['geometry']['coordinates'][0]
    xs=[q[0] for q in c]; ys=[q[1] for q in c]
    a=abs(sum(c[i-1][0]*c[i][1]-c[i][0]*c[i-1][1] for i in range(len(c))))/2
    print(p['piece'],p['h'],[round(min(xs),1),round(min(ys),1),round(max(xs),1),round(max(ys),1)],round(a,1))
