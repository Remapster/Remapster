import re,sys
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import polygonize,unary_union
s=open('drawing.svg').read()
L=[]
for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]*? d="([^"]+)"',s):
    if m[1] in('wall-38','ledge-tf1f29'):continue
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])]
    if m[2].strip().endswith('Z'):p.append(p[0])
    L.append(LineString(p))
import json
ext=json.load(open('scratch/ext.json'))
L+=[LineString(e) for e in ext]
L.append(box(0,0,2048,2048).exterior)
faces=list(polygonize(unary_union(L)))
floors=[]
for i,f in enumerate(faces):
    q=f.representative_point(); print(i,round(f.area),[round(v) for v in f.bounds],round(q.x),round(q.y),len(f.interiors))
import pickle;pickle.dump(faces,open('scratch/faces.pkl','wb'))
