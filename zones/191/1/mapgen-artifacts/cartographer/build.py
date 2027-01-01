# from the committed start drawing: closes the three notches, adds the rocks. Re-runnable.
import sys,re,json,subprocess
sys.path.insert(0,'.')
import numpy as np, measure, ximap, shapely
from scipy import ndimage as nd
t=open('drawing.svg').read()
def drop(a,pts,b):
    global t
    n=0
    for p in ([a,*pts,b],[b,*pts[::-1],a]):
        s=' L'.join(p); k=t.count(s); n+=k; t=t.replace(s,p[0]+' L'+p[-1])
    print('notch',a,b,n)
drop('1103,986',['1103,980','1110,968','1119,982'],'1119,987')
drop('991,1061',['991,1066','982,1080'],'973,1062')
drop('1306,1329',['1301,1329','1288,1322','1302,1313'],'1307,1313')
fd=re.search(r'id="floor-1".*? d="([^"]+)"',t)[1]
R=[[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',r)] for r in fd.split('Z') if r.strip()]
pools=R[-10:]; P=[shapely.Polygon(r) for r in pools]
F=shapely.Polygon(R[0]);
for r in R[1:-10]:F=F.difference(shapely.Polygon(r))
f,k,o=measure.heights('L0',500,250,1560,1740)
u,v=np.meshgrid(o[0]+(np.arange(f.shape[1])+.5)/k,o[1]+(np.arange(f.shape[0])+.5)/k)
inF=shapely.contains_xy(F,u,v); fin=np.isfinite(f)
lab=measure.floors(f,0.45); c=np.bincount(lab[fin])
ground=np.isin(lab,np.nonzero(c>6000)[0])
ob=~ground&inF
# the pools with the rocks beside them are drawn by hand below
near=shapely.contains_xy(shapely.union_all(P).buffer(16),u,v)
L,n=nd.label(ob); edge=np.unique(L[nd.binary_dilation(~inF,iterations=3)&(L>0)])
s=measure.sidecar('texturemap.full'); tk=s['size'][0]/2048
def colour(x,y):
    a=ximap.read_window('.','texturemap.full',int((x-1.5)*tk),int((y-1.5)*tk),int(3*tk),int(3*tk),s).reshape(-1,4)[:,:3].astype(float); return a.mean(0)
solid=nd.binary_opening(np.isin(L,edge),structure=nd.generate_binary_structure(2,1),iterations=4)
L2,n2=nd.label(solid)
cand=[]; merged=[]; skip=[]
for lb,src in ((L,cand),(L2,merged)):
    for i,sl in enumerate(nd.find_objects(lb),1):
        if lb is L and i in edge: continue
        m=lb[sl]==i; m=nd.binary_fill_holes(m); h,w=np.array(m.shape)/k; a=m.sum()[path]
        if a<60 or max(w,h)<9.5: continue
        org=(o[0]+sl[1].start/k,o[1]+sl[0].start/k)
        if lb is L2 and nd.binary_dilation(np.pad(m,3),iterations=2).any():
            g=measure.mask_polygon(m,k,org)
            if g.distance(shapely.union_all([F.boundary]))<2.5: 
                if a<400: merged.append(None) if False else None
                continue
        m4=nd.binary_closing(np.pad(m,6),structure=np.ones((3,3)),iterations=3)
        g=measure.mask_polygon(nd.binary_opening(m4,iterations=2),k,(org[0]-6/k,org[1]-6/k))
        if g.is_empty: continue
        if g.area<.7*a: skip.append(('band',a,g.centroid)); continue
        if g.geom_type!='Polygon': g=max(g.geoms,key=lambda q:q.area)
        src.append((round(a),round(w,1),round(h,1),g))
def water(g):
    p=g.representative_point(); r,gr,b=colour(p.x,p.y); return b>r+4
def poly(g):
    q=shapely.Polygon(g.exterior).buffer(.8).buffer(-.8)
    q=q.convex_hull.simplify(.9)  # a rock: no dents, which are only the steps of the height map
    r=[(round(x),round(y)) for x,y in q.exterior.coords[:-1]]
    r=[p for i,p in enumerate(r) if p!=r[i-1]]
    return r
rocks=[]
for kind,src in (('free',cand),('wall',merged)):
    for a,w,h,g in src:
        if any(g.intersects(p) for p in P): skip.append(('pool',a,g.centroid)); continue
        if water(g): skip.append(('water',a,g.centroid)); continue
        r=poly(g); rocks.append((kind,a,w,h,r))
rocks.sort(key=lambda r:(round(r[4][0][1]/64),r[4][0][0]))

# the rocks beside the pools: one shape for each kind of pool, by eye from the full texture, sharing the pool's edge
big=[(1050,406),(1055,401),(1056,398),(1052,394),(1043,393),(1035,396),(1031,402),(1028,411),(1028,420),(1031,427),(1035,429),(1038,421),(1039,416),(1046,412)]
rnd=[(916,593),(912,588),(913,582),(918,578),(925,579),(929,584),(929,590),(925,597),(921,597)]
low=[(912,601),(919,604),(921,606),(917,610),(911,609),(909,605)]
for i,r in enumerate(pools):
    for src,ref in (((big,),pools[0]),) if i<4 else (((rnd,low),pools[5]),):
        # the same pool point in both rings gives the offset
        dx=min(x for x,y in r)-min(x for x,y in ref); dy=min(y for x,y in r)-min(y for x,y in ref)
        for q in src: rocks.append(('pool',0,0,0,[(x+dx,y+dy) for x,y in q]))
json.dump([dict(kind=q[0],a=q[1],w=q[2],h=q[3],r=q[4]) for q in rocks],open('scratch/rocks.json','w'))
import collections; print(len(rocks),collections.Counter(q[0] for q in rocks),collections.Counter(x[0] for x in skip),[(x[0],x[1],round(x[2].x),round(x[2].y)) for x in skip if x[0]!='water'])
G=[shapely.Polygon(q[4]) for q in rocks]
for i,a in enumerate(G):
    assert a.is_valid,(i,rocks[i])
    if F.boundary.distance(a)<5: print('near wall',i,a.centroid,F.boundary.distance(a))
    for j in range(i):
        if a.distance(G[j])<3: print('near',rocks[i][4][0],rocks[j][4][0],round(a.distance(G[j]),1))
    for p in P:
        if a.intersection(p).area>0: print('over pool',i,a.intersection(p).area)
        elif a.distance(p)<4: print('by pool',rocks[i][0],i,round(a.distance(p),1))
for ft in json.load(open('features.geojson'))['features']:
    g=shapely.geometry.shape(ft['geometry'])
    for i,a in enumerate(G):
        if g.geom_type=='Point' and a.contains(g): print('marker in rock',ft['properties'],g,i)
D=lambda r:'M'+' L'.join('%d,%d'%p for p in r)+' Z'
m=re.search(r'(<path id="floor-1".*? d=")([^"]+)"',t)
t=t[:m.end(2)]+' '+' '.join(D(q[4]) for q in rocks)+t[m.end(2):]
els='\n'.join('<path id="wall-%d" class="rm-s-wall" data-layer="walls" d="%s"/>'%(i+1,D(q[4])) for i,q in enumerate(rocks))
i=t.index('</g>',t.index('id="canyons"')); t=t[:i]+els+'\n'+t[i:]
open('out/drawing.svg','w').write(t)
