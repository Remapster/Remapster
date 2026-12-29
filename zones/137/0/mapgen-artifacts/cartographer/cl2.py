from geo import *
from PIL import Image,ImageDraw
have,lab=ctx()
L={1:[58],3:[56,37],4:[63],6:[57],7:[63],8:[37],10:[30],13:[30],14:[30],15:[66],16:[54],17:[61],18:[52],19:[52,33],20:[30],21:[30],22:[54],23:[54]}
im=Image.open('views/bg.png').convert('RGB') if os.path.exists('views/bg.png') else None
d=ImageDraw.Draw(im) if im else None
for i,ls in L.items():
    s=nd.find_objects(lab)[i-1]; m=lab[s]==i
    oo=(o[0]+s[1].start/k,o[1]+s[0].start/k)
    T=M.mask_polygon(m,k,oo)
    for l in ls:
        g=M.mask_polygon(m&(f[s]>l),k,oo).buffer(1).buffer(-2).buffer(1)
        rim=T.exterior.buffer(1.6)
        for h in T.interiors: rim=rim.union(h.buffer(1.6))
        ln=shapely.line_merge(shapely.union_all([LineString(r.coords) for p in getattr(g,'geoms',[g]) if not p.is_empty for r in [p.exterior,*p.interiors]]).difference(rim).simplify(1.3))
        for q in getattr(ln,'geoms',[ln]):
            if q.length>12:
                print(i,l,' '.join(f'{x:.0f},{y:.0f}' for x,y in q.coords))
                if d: d.line([((x-480)*2,(y-620)*2) for x,y in q.coords],fill=(0,0,255),width=2)
if d: im.save('views/cl.png')
