import json,re
from shapely.geometry import shape,LineString
L=[]
for l in open('out/drawing.svg'):
    m=re.search(r'id="([^"]+)" data-layer="walls".*? d="([^"]*)"',l)
    if m:
        for s in m[2].split('M')[1:]:
            n=list(map(float,re.findall(r'-?[\d.]+',s)))
            if len(n)>3: L.append((m[1],LineString(list(zip(n[::2],n[1::2])))))
near=0;tot=0
for x in json.load(open('barriers.geojson'))['features']:
    if abs(x['properties']['long']-24.7)<.2 and x['properties']['most']<3.2:
        g=shape(x['geometry']);tot+=1
        # length of drawn wall inside the rock's box: a line along it, not just nearby
        hit=[(i,round(k.intersection(g.envelope.buffer(2)).length)) for i,k in L if k.intersection(g.envelope.buffer(2)).length>8]
        if hit: near+=1;print([round(v) for v in g.bounds],hit)
print(tot,'rocks,',near,'with a drawn line')
