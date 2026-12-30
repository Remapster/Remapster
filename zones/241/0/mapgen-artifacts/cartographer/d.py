import re,json,collections
a,b=[open(p).read().replace('><','>\n<').split('\n') for p in('scratch/before.svg','preview/map.svg')]
import difflib
for l in difflib.unified_diff(a,b,lineterm='',n=0): print(l[:420])
d=json.load(open('stops.geojson'))
print(collections.Counter(f['properties']['kind'] for f in d['features']))
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
ls=[]
for t in re.findall(r'<(?:path|polyline|polygon|line)[^>]*data-layer="(?:walls|walls-hidden)"[^>]*>',s):
    m=re.search(r' (?:d|points)="([^"]*)"',t)
    if not m: continue
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',m[1])]
    p=list(zip(n[::2],n[1::2]))
    if m[1].strip().upper().endswith('Z'):p.append(p[0])
    if len(p)>1: ls.append(LineString(p))
u=unary_union(ls).buffer(9)
r=[]
for f in d['features']:
    g=shape(f['geometry']); m=g.difference(u)
    if m.length>16: r.append((round(m.length/3.2,1),f['properties'],[round(v) for v in m.bounds]))
for x in sorted(r,key=lambda x:-x[0]): print(x[0],x[2],{k:v for k,v in x[1].items() if k in('kind','fall','beyond','from','down_to','way_back')})
