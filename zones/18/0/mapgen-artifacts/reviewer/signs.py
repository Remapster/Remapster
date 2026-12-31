import re
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely import affinity as A
dr=open('drawing.svg').read(); de=open('decor.svg').read()
def rings(d):
    return [[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)] for s in d.split('M') if s.strip()]
fl=[]
for m in re.finditer(r'<path[^>]*id="floor-[^>]*>',dr):
    p=None
    for r in rings(re.search(r' d="([^"]*)"',m.group(0)).group(1)):
        q=Polygon(r).buffer(0); p=q if p is None else p.symmetric_difference(q)
    fl.append(p)
F=unary_union(fl); S={}
for i,(w,h,ax,ay) in {1:(37,36,16.5,35),2:(42,34,14,33),3:(40,34,20.5,33)}.items():
    s=open(f'style/stencils/grid-edge-{i}.svg').read()
    d=re.search(r'rm-f-ink_deco" d="([^"]*)"',s).group(1); b=[]
    for sub in d.split('M')[1:]:
        n=list(map(float,re.findall(r'-?[\d.]+',sub))); b.append(box(min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2])))
    S[i]=(unary_union(b),w)
for m in re.finditer(r'<use id="(grid-edge-\d+)"[^>]*>',de):
    t=m.group(0); g=lambda k:float(re.search(rf' {k}="([^"]*)"',t).group(1))
    s,w=S[int(re.search(r'#rm-grid-edge-(\d)',t).group(1))]; k=g('width')/w
    p=A.affine_transform(s,[k,0,0,k,g('x'),g('y')])
    a=re.search(r'translate\(([\d.]+) 0\) scale\(-1 1\)',t)
    if a: p=A.affine_transform(p,[-1,0,0,1,float(a.group(1)),0])
    r=re.search(r'rotate\((\d+) ([\d.]+) ([\d.]+)\)',t)
    if r: p=A.rotate(p,float(r.group(1)),origin=(float(r.group(2)),float(r.group(3))))
    inn=p.intersection(F)
    if inn.is_empty: print(m.group(1),'clear, off edge by',round(p.distance(F),1)); continue
    from shapely.geometry import Point
    deep=max(F.boundary.distance(Point(c)) for q in getattr(inn,'geoms',[inn]) if q.geom_type=='Polygon' for c in q.exterior.coords) if inn.area else 0
    print(m.group(1),'px past line centre',round(deep,1),'floor area',round(p.intersection(F.buffer(-1.5)).area,1),[round(v) for v in inn.bounds])
