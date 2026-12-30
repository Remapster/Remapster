import sys; sys.path.insert(0,'scratch')
from banks import *
from scipy.ndimage import median_filter
from shapely.geometry import Point
BR={'b':[(685,750),(846,687)],'f':[(652,1262)],'g':[(1198,945)]}
out={}
for n,p in S.items():
    L=LineString(p)
    for it in range(3):                      # find the road's true middle
        C=[]
        for d in np.arange(0,L.length+.1,2):
            q=np.array(L.interpolate(d).coords[0]); a=np.array(L.interpolate(max(d-6,0)).coords[0]); b=np.array(L.interpolate(min(d+6,L.length)).coords[0])
            u=(b-a)/np.hypot(*(b-a)); nn=np.array([-u[1],u[0]]); t,v=prof(q,nn)
            w=(abs(t)<=6)&np.isfinite(v)
            if not w.any() or any(Point(q).distance(Point(b))<8 for b in BR.get(n,[])): C.append(q); continue
            base=v[w].min(); c=np.median(t[w&(v<base+1)]); C.append(q+nn*c)
        C=np.array(C); K=np.array([1,2,3,2,1])/9.
        P=np.vstack([C[[0,0]],C,C[[-1,-1]]]); C=np.stack([np.convolve(P[:,j],K,'valid') for j in(0,1)],1)
        L=LineString(C)
    for s in (-1,1):
        T=[];Q=[];N=[]
        for d in np.arange(0,L.length+.1,2):
            q=np.array(L.interpolate(d).coords[0]); a=np.array(L.interpolate(max(d-5,0)).coords[0]); b=np.array(L.interpolate(min(d+5,L.length)).coords[0])
            u=(b-a)/np.hypot(*(b-a)); nn=np.array([-u[1],u[0]]); t,v=prof(q,nn,10)
            w=(abs(t)<=2)&np.isfinite(v); e=None
            if w.any(): e,_=edge(t,v,0,s,v[w].min())
            T.append(np.nan if e is None else e); Q.append(q);N.append(nn)
        T=np.array(T); ok=np.flatnonzero(np.isfinite(T)); i0,i1=ok[0],ok[-1]
        T=np.interp(np.arange(len(T)),ok,T[ok]); T=median_filter(T,5)
        pts=np.array([Q[i]+N[i]*T[i] for i in range(i0,i1+1)])
        g=LineString(pts)
        cuts=BR.get(n,[])
        for b in cuts: g=g.difference(Point(b).buffer(1).union(LineString([(b[0]-4.5,b[1]),(b[0]+4.5,b[1])]).buffer(9.5,cap_style=2)))
        gs=list(getattr(g,'geoms',[g])); 
        for j,x in enumerate([x for x in gs if x.length>8]):
            y=x.simplify(1.0); c=[tuple(int(round(z)) for z in q) for q in y.coords]
            c=[c[0]]+[c[i] for i in range(1,len(c)) if c[i]!=c[i-1]]
            out[f'{n}{"NS"[s>0]}{j}']=c
for k,v in out.items(): print(k,round(LineString(v).length),LineString(v).is_simple,v)
json.dump(out,open('scratch/lines.json','w'))
from PIL import Image,ImageDraw
Z=6
for n,(x0,y0,x1,y1) in {'a':(545,605,700,770),'b':(680,675,895,765),'c':(815,765,960,960),'e':(570,1025,670,1085),'f':(515,1150,735,1340),'g':(990,930,1245,990)}.items():
    f,k2,_=M.heights('L0',x0,y0,x1,y1); lo,hi=np.nanpercentile(f,1),np.nanpercentile(f,99)
    im=np.where(np.isfinite(f),np.clip((f-lo)/(hi-lo),0,1)*200+30,0).astype('u1')
    I=Image.fromarray(im).resize(((x1-x0)*Z,(y1-y0)*Z),0).convert('RGB');D=ImageDraw.Draw(I)
    for v in out.values(): D.line([((a-x0)*Z,(b-y0)*Z) for a,b in v],fill=(255,60,40),width=6)
    I.save(f'views/L_{n}.png')
