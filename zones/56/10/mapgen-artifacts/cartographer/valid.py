import re,shapely
from shapely import Polygon
from shapely.validation import explain_validity
s=open('out/drawing.svg').read()
for m in re.finditer(r'<path id="(floor-\d+)"[^>]* d="([^"]+)"',s):
    rs=[[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',r)] for r in m[2].split('Z') if r.strip()]
    if min(map(len,rs))<4: print(m[0]); continue
    g=Polygon(rs[0],rs[1:])
    print(m[1],len(rs),round(g.area),explain_validity(g)) if not g.is_valid or len(rs)>3 else None
    for r in rs:
        if not Polygon(r).is_valid: print('  ring',explain_validity(Polygon(r)),len(r))
    if m[1]=='floor-8': print([ (Polygon(r).bounds,round(Polygon(r).area)) for r in rs])
