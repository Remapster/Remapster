import json,numpy as np,contourpy
from shapely.geometry import shape,Polygon,box
from shapely.ops import unary_union as U
from PIL import Image,ImageDraw
w=json.load(open('walkable.geojson'))
P={f['properties']['piece']:shape(f['geometry']).buffer(0) for f in w['features']}
nf=json.load(open('heightmap.main.json'))['notfloor']
def _p(n): return Polygon(n['px'][0],n['px'][1:]).buffer(0)
lava=U([_p(n) for n in nf if n['h'][1]<=12.5 and _p(n).area>900]).buffer(.3)
S=2
def load(t):
    a=np.zeros((2048*S,2048*S,3),np.uint8);a[:]=(250,248,240)
    k=8//S
    for q in json.load(open(f'texturemap.{t}.json'))['tiles']:
        im=np.asarray(Image.open(q['file']).convert('RGB'))[k//2::k,k//2::k]
        y,x=q['y']//k,q['x']//k; a[y:y+im.shape[0],x:x+im.shape[1]]=im
    a=a.astype(int)
    empty=(a.min(2)>225); orange=(a[...,0]>215)&(a[...,2]<90)&~empty
    return ~empty&~orange, orange
def vec(m):
    f=np.pad(m.astype(float),1)
    cg=contourpy.contour_generator(z=f,fill_type='OuterOffset')
    pts,off=cg.filled(.5,2)
    r=[]
    for p,o in zip(pts,off):
        rs=[(p[a:b]-.5)/S for a,b in zip(o[:-1],o[1:])]
        q=Polygon(rs[0],rs[1:]).buffer(0)
        if q.area>2:r.append(q)
    return U(r)
_r,_o=load('main');rockm,oram=vec(_r),vec(_o)
_r,_o=load('lower');rockl,oral=vec(_r),vec(_o)
def draw(items,fn,b=(460,690,1550,1490),S=2):
    x0,y0,x1,y1=b
    im=Image.new('RGB',(int((x1-x0)*S),int((y1-y0)*S)),'white');d=ImageDraw.Draw(im,'RGBA')
    for g,c,o in items:
        for q in getattr(g,'geoms',[g]):
            if q.geom_type!='Polygon':continue
            m=Image.new('L',im.size,0);e=ImageDraw.Draw(m)
            t=lambda r:[((a-x0)*S,(b-y0)*S) for a,b in r.coords]
            e.polygon(t(q.exterior),fill=255)
            for i in q.interiors:e.polygon(t(i),fill=0)
            im.paste(c,(0,0),m)
            for r in [q.exterior,*q.interiors]: d.line(t(r),fill=o,width=2)
    im.save(fn)
