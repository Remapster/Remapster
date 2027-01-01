# distance of each tree's true silhouette to roads, walls, water, other trees
import re
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely.affinity import scale,translate
D=open('out/decor.svg').read(); W=open('drawing.svg').read(); T=open('style/stencils/tree.svg').read()
P=lambda d:[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
def flat(d):
    t=re.findall(r'[A-Za-z]|-?[\d.]+',d); i=0; c=None; pts=[]; cur=(0,0)
    while i<len(t):
        if t[i].isalpha():
            c=t[i]; i+=1
            if c=='Z': continue
        n={'M':1,'L':1,'Q':2,'C':3}[c]
        q=[cur]+[(float(t[i+2*k]),float(t[i+2*k+1])) for k in range(n)]; i+=2*n
        if n==1: pts.append(q[1])
        else:
            for s in range(1,11):
                r=q; u=s/10
                while len(r)>1: r=[((1-u)*a[0]+u*b[0],(1-u)*a[1]+u*b[1]) for a,b in zip(r,r[1:])]
                pts.append(r[0])
        cur=q[-1]
    return Polygon(pts).buffer(0)
sym=T[T.index('<g class="rm-f-tree">'):T.index('<g class="rm-s-highlight">')]
shape=unary_union([flat(d) for d in re.findall(r' d="([^"]+)"',sym)])
roads={a:Polygon(P(b)).buffer(0) for a,b in re.findall(r'id="(road-\d+)"[^>]* d="([^"]+)"',D)}
water=unary_union([Polygon(P(m)).buffer(0) for m in re.findall(r'id="water-[^>]* d="([^"]+)"',D)])
walls={a:LineString(P(b)).buffer(1.5) for a,b in re.findall(r'id="(wall-\w+)"[^>]* d="([^"]+)"',W)}
def place(fx,top,w,h,mir):
    s=scale(shape,w/44,h/52,origin=(0,0)); s=translate(s,fx-w/2,top)
    return scale(s,-1,1,origin=(fx,0)) if mir else s
trees={}
for i,x,y,w,h,r in re.findall(r'id="(tree-\d+)"[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"([^>]*)',D):
    x,y,w,h=map(float,(x,y,w,h)); trees[i]=(x+w/2,y,w,h,'scale(-1' in r)
def near(g,skip):
    f=lambda d:min((round(g.distance(v),1),k) for k,v in d.items())
    return f(roads),f(walls),round(g.distance(water),1),f({k:place(*v) for k,v in trees.items() if k!=skip})
if __name__=='__main__':
    for k,v in trees.items():
        n=near(place(*v),k)
        if n[0][0]<3 or k in('tree-9','tree-12','tree-30'): print(k,v,n)
    print('candidates')
    for k,mv in {'tree-9':[(0,d) for d in range(5,12)],'tree-12':[(0,d) for d in range(5,12)],'tree-30':[(11,15)]}.items():
        fx,y,*r=trees[k]
        for a,b in mv: print(k,a,b,near(place(fx+a,y+b,*r),k))
    fx,y,w,h,m=trees['tree-30']; best=[]
    R=unary_union(list(roads.values())); WW=unary_union(list(walls.values())); O=unary_union([place(*v) for k,v in trees.items() if k!='tree-30'])
    for mi in (0,1):
      base=place(fx,y,w,h,mi)
      for a in range(-6,36,1):
        for b in range(-20,50,1):
            g=translate(base,a,b); c=R.distance(g)
            if c<2: continue
            c=min(c,WW.distance(g),water.distance(g),O.distance(g))
            if c>=2: best.append((round((a*a+b*b)**.5,1),round(c,1),a,b,mi))
    best.sort(); print(best[:12]); print(sorted(best,key=lambda t:-t[1]+t[0]/10)[:8])
