import re,json
from shapely.geometry import Polygon,LineString,shape
from shapely.ops import unary_union
d=open('decor.svg').read();s=open('drawing.svg').read()
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
walls={}
for t in re.findall(r'<path[^>]*data-layer="walls"[^>]*>',s):
    i=re.search(r'id="([^"]+)"',t).group(1);p=re.search(r' d="([^"]+)"',t).group(1)
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',p)];c=list(zip(n[::2],n[1::2]))
    if 'Z' in p:c.append(c[0])
    walls[i]=LineString(c)
for t in re.findall(r'<path id="trunk-\d+"[^>]*>',d):
    i=re.search(r'id="([^"]+)"',t).group(1);p=re.search(r' d="([^"]+)"',t).group(1)
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',p)];P=Polygon(list(zip(n[::2],n[1::2])))
    q=P.intersection(W)
    if q.area<5: continue
    near=sorted((round(q.distance(w)-1.5,1),k) for k,w in walls.items() if q.distance(w)>.5 and q.distance(w)<11)
    print(i,'on floor',round(q.area),'free to other walls',near[:3])
