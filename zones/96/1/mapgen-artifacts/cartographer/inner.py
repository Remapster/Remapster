import re,subprocess,json
from shapely.geometry import LineString,Polygon,Point,shape
from shapely.ops import unary_union
src=open('out/drawing.svg').read()
W=[]
for m in re.finditer(r'<path id="(\S+)" class="\S+" data-layer="walls"[^>]* d="([^"]+)"',src):
    n=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    W.append(LineString(n+([n[0]] if 'Z' in m[2] else [])))
U=unary_union(W)
fl=shape(json.load(open('scratch/clean.json')))
for m in re.finditer(r'<path id="(\S+)"[^>]*data-trace="(\S+)" data-h="(\S+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    n=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[4])]
    L=LineString(n+([n[0]] if 'Z' in m[4] else [])); I=L.difference(U.buffer(4))
    if I.length>4 and fl.buffer(-3).intersects(I): print(m[1],m[2],'h',m[3],'len',round(L.length,1),'free',round(I.length,1),m[4])
