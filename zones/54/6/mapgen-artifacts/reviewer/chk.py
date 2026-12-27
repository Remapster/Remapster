from PIL import Image
im=Image.open('views/map-1088-960-1150-1022-x10.png').convert('RGB')
for y in (972,978,982): print(y,[(x,im.getpixel(((x-1088)*10+5,(y-960)*10+5))) for x in range(1098,1142,2)])
im=Image.open('views/map-836-1088-900-1156-x10.png').convert('RGB')
for y in (1130,1136): print(y,[(x,im.getpixel(((x-836)*10+5,(y-1088)*10+5))) for x in range(842,892,2)])
import json,re
try:
    from shapely.geometry import shape,Polygon
    from shapely.ops import unary_union
    s=open('drawing.svg').read()
    ps=[]
    for m in re.finditer(r'<path id="(floor-\d)"[^>]* d="([^"]+)"',s):
        subs=[ [tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',q)] for q in m[2].split('M') if q.strip()]
        ps.append(Polygon(subs[0],subs[1:]).buffer(0))
    f=unary_union(ps)
    w=json.load(open('walkable.geojson'))
    u=unary_union([shape(g['geometry']).buffer(0) for g in w['features']])
    print('area walk',u.area,'drawn',ps[0].area)
    for n,d in (('walk not drawn',u.difference(f)),('drawn not walk',ps[0].difference(u))):
        for g in sorted(getattr(d,'geoms',[d]),key=lambda g:-g.area)[:14]:
            r=max((k/4 for k in range(0,60) if not g.buffer(-k/4).is_empty),default=0)
            print(n,round(g.area,1),[round(v) for v in g.bounds],'halfwidth',r)
except ImportError as e: print(e)
