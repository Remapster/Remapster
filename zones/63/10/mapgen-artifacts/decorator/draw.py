import pickle,re,sys
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
fill=sys.argv[1]; layer=sys.argv[2]
gs,floor=pickle.load(open('scratch/g.pkl','rb'))
ps=[g for g in gs if g.area>60 and g.intersection(floor).area/g.area>.9]
def ring(pts):
    # closed smooth curve through whole-px points
    out=[]
    for x,y in pts:
        p=(round(x),round(y))
        if not out or p!=out[-1]: out.append(p)
    if out[0]==out[-1]: out.pop()
    n=len(out); s=f'M{out[0][0]},{out[0][1]}'
    f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
    for i in range(n):
        a,b,c,d=out[i-1],out[i],out[(i+1)%n],out[(i+2)%n]
        s+=' C'+' '.join(f(b[k]+(c[k]-a[k])/6)+(',' if k==0 else '') for k in (0,1)).replace(', ',',')
        s+=' '+f(c[0]-(d[0]-b[0])/6)+','+f(c[1]-(d[1]-b[1])/6)+f' {c[0]},{c[1]}'
    return s+' Z'
safe=floor.buffer(-3.2)
M=[(1056,990),(1052,984),(1046,982),(1039,984),(1034,990),(1033,998),(1030,1003),(1031,1009),(1036,1011),(1043,1009),(1047,1012),(1048,1017),(1053,1018),(1062,1014),(1068,1007),(1069,998),(1067,991),(1063,989),(1062,992),(1065,1000),(1063,1006),(1058,1008),(1052,1006),(1050,1000),(1044,998),(1039,996),(1037,992),(1041,987),(1046,986),(1050,989),(1051,994),(1054,994)]
R={0:lambda x,y:(x,y),90:lambda x,y:(-y,x),180:lambda x,y:(-x,-y),270:lambda x,y:(y,-x)}
els=[]
def out(i,name,ds,q,g):
    els.append(f'<path id="lava-{i}" data-name="{name}" data-layer="{layer}" class="{fill} rm-s-water_edge" fill-rule="evenodd" d="{ds}"/>')
    print(i,[round(x) for x in q.bounds],'iou',round(q.intersection(g).area/q.union(g).area,2),'clear',round(q.distance(floor.boundary),1),'valid',q.is_valid)
for i,g in enumerate(sorted(ps,key=lambda g:(round(-g.area/50),g.bounds[1],g.bounds[0])),1):
    if g.area>300:
        cx,cy=(g.bounds[0]+g.bounds[2])/2,(g.bounds[1]+g.bounds[3])/2
        if g.bounds[0]<970: cx-=1;cy-=1   # clear of the wall line
        best=max(([(round(cx+u),round(cy+v)) for u,v in (R[r](x-1049.5,y-1000) for x,y in M)] for r in R),key=lambda p:Polygon(p).buffer(0).intersection(g).area)
        q=Polygon(best); out(i,'Lava pool',ring(best),q,g); continue
    q=g.simplify(.5)
    ext=q.exterior.coords
    q=Polygon(ext).intersection(safe)
    if hasattr(q,'geoms'): q=max(q.geoms,key=lambda p:p.area)
    q=q.buffer(-1.5).buffer(1.5).simplify(1.3)
    # start away from the seam: drop points closer than 3 px to the one before
    pts=[]
    for p in list(q.exterior.coords)[:-1]:
        if all((p[0]-o[0])**2+(p[1]-o[1])**2>=9 for o in pts): pts.append(p)
    ds=ring(pts)
    if g.interiors:
        c=Polygon(g.interiors[0]).centroid; x,y=round(c.x),round(c.y)
        ds+=' '+ring([(x-4,y),(x-2,y-3),(x+2,y-3),(x+4,y),(x+2,y+3),(x-2,y+3)])
    out(i,'Lava pool',ds,Polygon(pts),g)
s=open('out/decor.svg').read()
s=re.sub(r'(<g id="cavern"[^>]*>).*?</g>',lambda m:m.group(1)+'\n'+'\n'.join(els)+'\n</g>',s,flags=re.S)
open('out/decor.svg','w').write(s)
