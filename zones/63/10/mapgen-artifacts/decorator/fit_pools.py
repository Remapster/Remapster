import re
from shapely.geometry import Polygon
D=open('drawing.svg').read(); p='out/decor.svg'; S=open(p).read()
walls={m[1]:m[2] for m in re.finditer(r'<path id="(wall-\d+)"[^>]* d="([^"]+)"',D)}
pair={'lava-1':'wall-3','lava-2':'wall-4','lava-3':'wall-8','lava-4':'wall-9','lava-5':'wall-11'}
def pts(d): return [tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',d)]
for l,w in pair.items():
    S,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]+'%l,lambda m:m[1]+walls[w],S); assert n==1
open(p,'w').write(S)
lava=dict(re.findall(r'<path id="(lava-\d+)"[^>]* d="([^"]+)"',S))
print('unmatched fills:',[l for l,d in lava.items() if d not in walls.values()],'walls without fill:',[w for w,d in walls.items() if w in [f'wall-{i}' for i in range(1,20)] and d not in lava.values()])
ref=None
for l in pair:
    P=Polygon(pts(lava[l])); q=pts(lava[l]); forms=[]
    for r in range(4):
        x0=min(a for a,b in q); y0=min(b for a,b in q)
        forms.append(frozenset((a-x0,b-y0) for a,b in q)); q=[(-b,a) for a,b in q]
    ref=ref or forms[0]
    print(l,'valid',P.is_valid,'area',P.area,'same shape as lava-1:',ref in forms)
