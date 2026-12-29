import re
from PIL import Image
a=Image.new("RGB",(1400,700))
for i,p in enumerate(("935,1142","834,902")): a.paste(Image.open(f"views/s-{p}.png").convert("RGB"),(700*i,0))
a.save("views/trees2.png")
try:
    from shapely.geometry import LineString,Polygon
    from shapely.ops import unary_union
except ImportError: raise SystemExit("no shapely")
s=open("drawing.svg").read(); L=[]
for m in re.finditer(r'<(polyline|polygon|path)\b[^>]*>',s):
    t=m.group(0)
    if 'rm-s-' not in t and 'floor-L1' not in t: continue
    d=re.search(r'(?:points| d)="([^"]*)"',t)
    if not d: continue
    n=list(map(float,re.findall(r'-?\d+(?:\.\d+)?',d.group(1)))); p=list(zip(n[::2],n[1::2]))
    if m.group(1)!='polyline': p.append(p[0])
    L.append(LineString(p))
U=unary_union(L)
T=[(14.6,54),(15,44),(9,44),(1.6,41),(7.2,30.8),(4.6,31),(10.4,20.8),(8,21),(13.4,11.8),(11.5,12),(16,2),(20.5,12),(18.6,11.8),(24,21),(21.6,20.8),(27.4,31),(24.8,30.8),(30.4,41),(23,44),(17,44),(17.4,54)]
for x,y in [(834,902),(881,1156),(935,1142),(968,959),(1029,1016),(1040,826),(1090,956)]:
    out=[]
    for k in (1,.95,.9,.65,.5):
        f=lambda X,Y:Polygon([(X+(a-16)*k,Y+(b-54)*k) for a,b in T]).buffer(0)
        c=[((dx*dx+dy*dy)**.5,dx,dy) for dx in range(-40,41) for dy in range(-20,50) if f(x+dx,y+dy).distance(U)>=3]
        out.append((k,round(f(x,y).distance(U),1),[round(v,1) for v in min(c)] if c else None))
    print((x,y),out)
