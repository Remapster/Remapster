import re,sys
from shapely.geometry import LineString,Polygon,box,Point
from shapely.ops import unary_union,polygonize
s=open('drawing.svg').read()
lines=[];floors=[]
for m in re.finditer(r'<path id="([^"]+)" data-layer="([^"]+)"[^>]*? d="([^"]+)"',s):
    i,l,d=m.groups()
    for sp in re.findall(r'M[^M]+',d):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sp)]
        if l.startswith('floor') or l=='context': floors.append(Polygon(p).buffer(0)); lines.append(LineString(p+[p[0]]))
        else: lines.append(LineString(p+([p[0]] if 'Z' in sp else [])))
fl=unary_union(floors)
lines+= [box(0,0,2048,2048).exterior]
lines+= [LineString([(840,746),(800,672),(700,560),(480,330),(200,0)]),LineString([(1084,747),(1100,660),(1160,500),(1260,260),(1360,0)])]
u=unary_union(lines)
fs=[f for f in polygonize(u)]
if __name__=='__main__':
    print(unary_union(lines).geom_type)
    for f in sorted(fs,key=lambda f:-f.area):
        r=f.difference(fl.buffer(.5)).buffer(-1).area
        if r>4: 
            p=f.representative_point(); print(round(f.area),round(r),(round(p.x),round(p.y)),[round(v) for v in f.bounds])
