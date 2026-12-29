import numpy as np, shapely
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union, linemerge
X0,Y0=320,250; K=2
def ls(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='LineString' and not p.is_empty]
def ras(items,w,shape):
    im=Image.new('L',(shape[1],shape[0]),0); d=ImageDraw.Draw(im)
    for l in items: d.line([((x-X0)*K,(y-Y0)*K) for x,y in l.coords],fill=1,width=w,joint='curve')
    return np.array(im)>0
def polyr(g,shape):
    im=Image.new('L',(shape[1],shape[0]),0); d=ImageDraw.Draw(im)
    for p in getattr(g,'geoms',[g]):
        d.polygon([((x-X0)*K,(y-Y0)*K) for x,y in p.exterior.coords],fill=1)
        for r in p.interiors: d.polygon([((x-X0)*K,(y-Y0)*K) for x,y in r.coords],fill=0)
    return np.array(im)>0
def openup(L,coast,floor,pond,tun):
    r=np.load('scratch/rng.npy'); free=(r<1.1)&(r>=0); n2=(1590*K,1440*K)
    dt=nd.distance_transform_edt(free)*1.25/4            # yalm to the nearest steep spot
    dt=dt.reshape(n2[0],2,n2[1],2).max((1,3))
    F=polyr(floor,n2)&~polyr(pond,n2)
    C=ras(coast,6,n2); seeds=[(1380,900),(1240,1680)]; shut=set(); cuts=[]
    for it in range(260):
        ink=ras(L,11,n2)|C; lab,n=nd.label(F&~ink); sz=np.bincount(lab.ravel())
        main={lab[(y-Y0)*K,(x-X0)*K] for x,y in seeds}-{0}
        isl=[i for i in np.argsort(-sz) if i and i not in main and sz[i]>200*K*K]
        todo=None
        M=np.isin(lab,list(main))
        for i in isl:
            I=lab==i; cy,cx=nd.maximum_position(np.where(I,dt,0)); key=(cy//8,cx//8)
            if key in shut: continue
            b=nd.find_objects(I.astype(int))[0]; p=60*K; b=tuple(slice(max(0,q.start-p),q.stop+p) for q in b)
            for t in (3,2,1.4,1,.7,.45):
                l2,_=nd.label(dt[b]>=t); a=set(np.unique(l2[I[b]]))-{0}; c=set(np.unique(l2[M[b]]))-{0}
                if a&c: todo=(t,b,I,l2,a&c); break
            if todo: break
            shut.add(key); cuts.append(('shut',cx/K+X0,cy/K+Y0,sz[i][path]))
        if not todo: break
        t,b,I,l2,cm=todo; W=np.isin(l2,list(cm)); src=I[b]&W; dst=M[b]&W
        # breadth-first from the island to the main ground, through the ink only
        d=np.full(W.shape,-1); fr=src.copy(); d[fr]=0; k=0; st=np.ones((3,3))
        while not (fr&dst).any():
            fr=nd.binary_dilation(fr,st)&W&(d<0); k+=1
            if not fr.any(): break
            d[fr]=k
        y,x=np.argwhere(fr&dst)[0]; path=[(y,x)]
        while d[y,x]>0:
            nb=[(y+a,x+c) for a in(-1,0,1) for c in(-1,0,1) if 0<=y+a<d.shape[0] and 0<=x+c<d.shape[1] and d[y+a,x+c]==d[y,x]-1]; y,x=nb[0]; path.append((y,x))
        P=[((x+b[1].start)/K+X0,(y+b[0].start)/K+Y0) for y,x in path]
        g=(LineString(P) if len(P)>1 else Point(P[0])).buffer(max(5.5,min(t/1.25+3,8)))
        new=[]
        for q in L:
            for h in ls(q.difference(g)):
                if h.length>=8 or h.length==q.length: new.append(h)
        if sum(q.length for q in new)>=sum(q.length for q in L)-.5: shut.add(tuple(v//8 for v in nd.maximum_position(np.where(I,dt,0)))); cuts.append(('noline',*P[0],0)); continue
        L=new; cuts.append((f'open {t}',*P[len(P)//2],len(P)/K))
    for c in cuts: print(c[0],*[round(float(v)) for v in c[1:]])
    return L
