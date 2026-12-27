import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import Polygon
from shapely.ops import unary_union
m=np.load('scratch/m.npz'); wat,walk,tex=m['wat'],m['walk'],m['tex']
def polys(mask,tol,mina,up=2):
    # trace mask -> polygons through run rectangles
    from shapely.geometry import box
    R=[]
    for y in np.where(mask.any(1))[0]:
        r=np.flatnonzero(np.diff(np.r_[0,mask[y].astype(int),0]))
        R+= [box(a,y,b,y+1) for a,b in zip(r[::2],r[1::2])]
    u=unary_union(R)
    out=[]
    for p in getattr(u,'geoms',[u]):
        if p.area<mina: continue
        p=p.simplify(1.2).buffer(3,join_style=1).buffer(-6).buffer(3).simplify(tol)
        out+=list(getattr(p,'geoms',[p]))
    return [p for p in out if p.area>mina]
if __name__=='__main__':
    land=walk|wat
    land=nd.binary_closing(land,iterations=2)
    land=nd.binary_opening(land,iterations=3)
    L=polys(land,2.0,400); W=polys(wat,1.5,400)
    im=Image.fromarray(tex[384:1664,384:1536]).resize((1152*3,1280*3)); d=ImageDraw.Draw(im)
    T=lambda c:((c[0]-384)*3,(c[1]-384)*3)
    for tag,P,col in (('L',L,(255,0,255)),('W',W,(0,220,255))):
        for i,p in enumerate(P):
            for k,r in enumerate([p.exterior,*p.interiors]):
                if Polygon(r).area<92: continue
                c=[tuple(round(v) for v in q) for q in r.coords][:-1]
                print(f'{tag}{i}.{k} area {Polygon(r).area/10.24:.0f}:',' '.join(f'{n}:{a},{b}' for n,(a,b) in enumerate(c)))
                d.line([T(q) for q in c+c[:1]],fill=col,width=3)
                for n,q in enumerate(c): d.text(T(q),str(n),fill=(255,255,0))
    im.save('scratch/contour.png')
