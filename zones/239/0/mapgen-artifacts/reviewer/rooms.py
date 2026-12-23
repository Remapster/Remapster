import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
g=json.load(open('rooms.geojson'));print(g.keys(),g['features'][0]['properties'])
d=open('drawing.svg').read();out={}
for m in re.finditer(r'<path id="(floor-\d+)"[^>]*data-sub-area="(\d+)"[^>]*',d):
    print(m.group(1),m.group(2))
    p=re.search(r' d="([^"]+)"',m.group(0)).group(1)
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',p)]
    out[m.group(2)]=Polygon(list(zip(n[::2],n[1::2]))).buffer(0)
for f in g['features']:
    s=shape(f['geometry']);p={k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))}
    print([round(x) for x in s.bounds],round(s.area),str(p)[:260])
for k,o in out.items(): print(k,[round(x) for x in o.bounds],round(o.area))
