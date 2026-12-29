import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as nd
import shapely
from shapely.geometry import LineString
X0,Y0=320,250
sl=np.load('scratch/slope.npy'); h=np.load('scratch/h.npy'); ok=np.isfinite(sl)
def thin(m):
    m=np.pad(m,1).astype(np.uint8)
    while True:
        ch=False
        for st in (0,1):
            P=[np.roll(m,s,(0,1)) for s in ((1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1),(0,1),(1,1))]
            B=sum(p.astype(int) for p in P); A=sum(((P[i]==0)&(P[(i+1)%8]==1)).astype(int) for i in range(8))
            p2,p4,p6,p8=P[0],P[2],P[4],P[6]
            c=(p2*p4*p6==0)&(p4*p6*p8==0) if st==0 else (p2*p4*p8==0)&(p2*p6*p8==0)
            d=(m==1)&(B>=2)&(B<=6)&(A==1)&c
            if d.any(): m[d]=0; ch=True
        if not ch: break
    return m[1:-1,1:-1].astype(bool)
def lines(sk,prune=7):
    pts=set(map(tuple,np.argwhere(sk)))
    nb=lambda p:[(p[0]+a,p[1]+b) for a in(-1,0,1) for b in(-1,0,1) if (a or b) and (p[0]+a,p[1]+b) in pts]
    def run():
        N={p:nb(p) for p in pts}
        # drop diagonal links that a 4-link pair already makes
        for p in pts:
            N[p]=[q for q in N[p] if not(abs(q[0]-p[0])+abs(q[1]-p[1])==2 and ((p[0],q[1]) in pts or (q[0],p[1]) in pts))]
        node={p for p in pts if len(N[p])!=2}; seen=set(); out=[]
        for p in node:
            for q in N[p]:
                if (p,q) in seen: continue
                path=[p,q]; seen.add((p,q))
                while path[-1] not in node:
                    n=[r for r in N[path[-1]] if r!=path[-2]]
                    if not n: break
                    path.append(n[0])
                seen.add((path[-1],path[-2])); out.append(path)
        used={x for l in out for x in l}
        for p in pts-used:
            if p in used: continue
            path=[p]; used.add(p)
            while True:
                n=[r for r in N[path[-1]] if r not in used]
                if not n: break
                path.append(n[0]); used.add(n[0])
            path.append(p); out.append(path)
        deg={p:len(N[p]) for p in node}
        return out,deg
    for _ in range(3):
        out,deg=run(); cut=False
        for l in out:
            if len(l)<prune and ((deg.get(l[0],2)==1 and deg.get(l[-1],2)>2) or (deg.get(l[-1],2)==1 and deg.get(l[0],2)>2)):
                for x in l:
                    if deg.get(x,2)<=2: pts.discard(x)
                cut=True
        if not cut: break
    out,deg=run()
    # merge through joints: longest straight continuation not needed
    return [[(x+X0,y+Y0) for y,x in l] for l in out]
if __name__=='__main__':
    s=np.nan_to_num(sl); 
    lo=(s>0.68); hi=(s>0.95)
    lab,n=nd.label(lo,np.ones((3,3)))
    good=np.unique(lab[hi]); m=np.isin(lab,good[good>0])
    m=nd.binary_closing(m,iterations=1)
    L=lines(thin(m))
    # merge degree-2 joins by shapely
    ml=shapely.line_merge(shapely.MultiLineString([l for l in L if len(l)>1]))
    out=[]
    for g in getattr(ml,'geoms',[ml]):
        if g.length<12: continue
        out.append([(round(x),round(y)) for x,y in g.simplify(1.3).coords])
    json.dump(out,open('scratch/banks.json','w')); print(len(out),sum(LineString(l).length for l in out))
    H=np.nan_to_num(h,nan=-20); base=np.clip((H+10)*4+20,0,255).astype('uint8'); 
    for name,(a,b,c,d) in {'N':(690,500,1410,1000),'E':(1100,640,1710,1240),'W':(320,840,960,1440),'S':(440,1320,1100,1840),'I':(1110,1520,1390,1810)}.items():
        z=2; im=Image.fromarray(base[b-Y0:d-Y0,a-X0:c-X0]).convert('RGB').resize(((c-a)*z,(d-b)*z)); dr=ImageDraw.Draw(im)
        for i,l in enumerate(out):
            dr.line([((x-a)*z,(y-b)*z) for x,y in l],fill=(255,60,60),width=2)
            x,y=l[len(l)//2]; dr.text(((x-a)*z+3,(y-b)*z),str(i),fill=(255,255,0))
        for gx in range(a//50*50+50,c,50): dr.text(((gx-a)*z,0),str(gx),fill=(0,255,255)); dr.line([((gx-a)*z,0),((gx-a)*z,8)],fill=(0,255,255))
        for gy in range(b//50*50+50,d,50): dr.text((0,(gy-b)*z),str(gy),fill=(0,255,255))
        im.save(f'scratch/b{name}.png')
