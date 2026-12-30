# r0, 2026-12-28: hills as closed outlines, Parradamo Tor's floor from the heights. Reads scratch/prev.svg.
import sys,re,json;sys.path[:0]=['.','scratch']
import numpy as np,shapely,measure
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,box,Point,shape
from shapely.ops import linemerge,unary_union
from tor_mask import tor
def polys(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
def lines(g):
    if g.geom_type in('MultiLineString','GeometryCollection'): g=linemerge([l for l in g.geoms if l.geom_type=='LineString'])
    return [l for l in getattr(g,'geoms',[g]) if l.geom_type=='LineString' and l.length>0]
rnd=lambda g:shapely.set_precision(g,1.0)
src=open('scratch/prev.svg').read()
els=[(m[0],dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))) for m in re.finditer(r'<path [^>]*/>',src)]
rings=lambda d:[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in d.split('M')[1:]]
grp={}
for m in re.finditer(r'<g id="([\w-]+)"[^>]*>(.*?)</g>',src,re.S):
    for i in re.findall(r'<path id="([^"]+)"',m[2]): grp[i]=m[1]
P={}
for t,a in els:
    if a['data-layer']=='floor-L0' and grp[a['id']] in('west-plain','east-plain'): P[grp[a['id']]]=Polygon(max((Polygon(r) for r in rings(a['d'])),key=lambda p:p.area).exterior)
# ---- the Tor
f,k,o,w,s,m=tor(lim=50)
fin=np.isfinite(f);h=np.where(fin,f,0);c=nd.gaussian_filter(fin.astype(float),1.6);g=nd.gaussian_filter(h,1.6)/np.maximum(c,1e-6)
gy,gx=np.gradient(g,1.25/k);s2=np.degrees(np.arctan(np.hypot(gx,gy)))
lb,n=nd.label(w&~m,np.ones((3,3)))
for i,sl in enumerate(nd.find_objects(lb),1):          # the arcs on the smooth top are steps of the picture's heights, no cliffs
    q=lb[sl]==i
    if (f[sl][q].min()>15 and np.percentile(s2[sl][q],75)<60 and q.sum()<150) or (np.percentile(s2[sl][q],75)<47 and f[sl][q].min()>9): m[sl]|=q
yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]];U,V=o[0]+(xs:=xx+.5)/k,o[1]+(yy+.5)/k
hi=nd.binary_opening(np.where(fin,f,60)>-13.5,np.ones((9,9)));l,_=nd.label(hi);hi=l==l[int((1105-o[1])*k),int((1300-o[0])*k)]
zone=max(polys(measure.mask_polygon(hi,k,o)),key=lambda p:p.area);zone=Polygon(Polygon(zone.exterior).buffer(5).buffer(-1).simplify(.6).exterior)
def fine(mask,sig=.75,z=3):
    a=nd.gaussian_filter(np.kron(mask,np.ones((z,z))).astype(float),sig*z/2)>.5
    return measure.mask_polygon(a,k*z,o)
from joins import join
m,_=join(f,m,k)
F=fine(m)
torfloor=F.intersection(zone)
torfloor=unary_union([p for p in polys(torfloor) if p.area>1.2])
# ---- hills: over 1.7 yalm above the ground round them
B=(556,770,1530,1340);H,k,o2=measure.heights('land',*B);H=np.where(np.isfinite(H),H,60)
H=nd.median_filter(H,5)[::2,::2];T=H-nd.grey_opening(H,(52,52));K=k/2
yy,xx=np.mgrid[0:T.shape[0],0:T.shape[1]];X,Y=o2[0]+(xx+.5)/K,o2[1]+(yy+.5)/K
plain=unary_union(list(P.values()));inn=shapely.contains_xy(plain.buffer(-1.5),X,Y);inz=shapely.contains_xy(zone,X,Y)
# no hill where the way into a tunnel is
M=(T>1.7)&inn&~inz
lab,n=nd.label(M);keep=np.zeros(M.shape,bool)
for i,sl in enumerate(nd.find_objects(lab),1):
    q=lab[sl]==i
    if q.sum()<12*K*K or T[sl][q].max()<3.2: continue
    if not nd.binary_opening(np.pad(q,2),np.ones((4,4))).any(): continue
    keep[sl]|=q
W0=unary_union([shape(q['geometry']).buffer(0) for q in json.load(open('walkable.geojson'))['features']])
no=~shapely.contains_xy(W0,X,Y)&inn&~inz&(T<=1.7);no=nd.binary_opening(no,np.ones((5,5)))
lab,n=nd.label(no)
for i,sl in enumerate(nd.find_objects(lab),1):
    q=lab[sl]==i
    if q.sum()>=9*K*K and q.sum()>.55*q.size: keep[sl]|=q
R=measure.mask_polygon(keep,K,o2).simplify(.4).buffer(.2)
R=shapely.transform(R,lambda c:c-.3)      # the 2-per-px grid rounds half up
shut=R.buffer(.5,join_style=2).buffer(-.5,join_style=2)
np.savez('scratch/field.npz',T=T,keep=keep)
obs=[]
for p in polys(shut):
    q=Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>25])
    if q.area<130: q=max(polys(q.buffer(2.2).buffer(-2.2)),key=lambda z:z.area)     # a small rock: no hooks
    q=q.simplify(1.0 if p.area>60 else .8);q=rnd(q)
    obs+=[z for z in polys(q) if z.area>=10]
obs=unary_union(obs)
edge=plain.exterior if plain.geom_type=='Polygon' else unary_union([p.exterior for p in plain.geoms])
OPEN=json.load(open('scratch/open.json'))      # ways under rock arches, seen in 3D: [x,y,yaw,width,kind]
def cut(x,y,yaw,wd,kind):
    a=np.radians(yaw);dx,dy=np.sin(a),-np.cos(a);r=5 if kind!='gap' else 6
    return LineString([(x-dx*r,y-dy*r),(x+dx*r,y+dy*r)]).buffer(wd/2,cap_style=2)
fs=json.load(open('walkable.geojson'))['features']
PIL=[shape(q['geometry']).buffer(0).simplify(.7) for q in fs if q['properties']['level']==1 and q['properties']['piece']>=14]   # the pillars under the arches
cuts=unary_union([cut(*c) for c in OPEN]+[q.buffer(3.6) for q in PIL])
def carve(obs,cuts):
    out=[]
    for p in polys(obs):
        if p.intersection(cuts).area<.2: out.append(p);continue
        out+=[z for q in polys(p.difference(cuts).buffer(-.6,join_style=2).buffer(.6,join_style=2)) for z in polys(rnd(q.simplify(.6))) if z.area>=10]
    return unary_union(out)
obs=unary_union([carve(obs,cuts)]+[max(polys(rnd(q)),key=lambda z:z.area) for q in PIL])
# narrow ways between two hills: at least 4.8 px, else their lines close them
def widen(obs,half=2.4):
    b=(556,770,1530,1340);q=4;Yy,Xx=np.mgrid[0:(b[3]-b[1])*q,0:(b[2]-b[0])*q];Xx=b[0]+(Xx+.5)/q;Yy=b[1]+(Yy+.5)/q
    lab=np.zeros(Xx.shape,int);ps=polys(obs)
    for i,p in enumerate(ps,2):
        x0,y0,x1,y1=p.bounds;sl=(slice(int((y0-b[1])*q)-1,int((y1-b[1])*q)+2),slice(int((x0-b[0])*q)-1,int((x1-b[0])*q)+2))
        lab[sl][shapely.contains_xy(p,Xx[sl],Yy[sl])]=i
    lab[~shapely.contains_xy(plain,Xx,Yy)]=1
    d,ix=nd.distance_transform_edt(lab==0,return_indices=True);v=lab[ix[0],ix[1]]
    e=np.zeros(v.shape,bool);e[:,1:]|=v[:,1:]!=v[:,:-1];e[1:]|=v[1:]!=v[:-1]
    e&=(d<half*q)&(lab==0)&FREE(Xx,Yy)
    near=nd.distance_transform_edt(~e)<half*q
    zone_=measure.mask_polygon(near,q,(b[0],b[1])).simplify(.3)
    out=[]
    for p in ps:
        if p.area<70 or p.intersection(zone_).area<.2: out.append(p);continue
        out+=[z for q in polys(p.difference(zone_).buffer(-.5,join_style=2).buffer(.5,join_style=2)) for z in polys(rnd(q.simplify(.6))) if z.area>=10]
    return unary_union(out)
f3,k3,o3=measure.heights('land',*B)
def FREE(x,y):
    j=np.clip(((x-o2[0])*K).astype(int),0,T.shape[1]-1);i=np.clip(((y-o2[1])*K).astype(int),0,T.shape[0]-1)
    return (T[i,j]<=1.9)&shapely.contains_xy(W0,x,y)
obs=widen(obs)
ways=json.load(open('scratch/ways.json')) if __import__('os').path.exists('scratch/ways.json') else []
if ways: obs=carve(obs,unary_union([LineString(q).buffer(2.5) for q in ways]))
# a hill against the outer wall runs on into it
rim=[p for p in polys(obs) if p.distance(edge)<1.5 and p.within(edge.buffer(8))]   # banks along the outer wall, no hills
obs=unary_union([p for p in polys(obs) if not any(p is r or p.equals(r) for r in rim)])
near=[p for p in polys(obs) if p.distance(edge)<2.6]
print('banks left out',[tuple(map(round,p.representative_point().coords[0])) for p in rim])
obs=unary_union([obs]+[rnd(p.union(p.buffer(3.2).difference(plain.buffer(-3)))) for p in near]).buffer(0)
courts=[Polygon(r) for p in polys(obs) for r in p.interiors]
print('hills and rocks',len(polys(obs)),'against the wall',len(near),[tuple(map(round,p.representative_point().coords[0])) for p in near],'courts',[(round(c.area),tuple(map(round,c.representative_point().coords[0]))) for c in courts])
# ---- write
def fm(cs,dp=0): return ' L'.join(f'{x:.{dp}f},{y:.{dp}f}' if dp else f'{round(x)},{round(y)}' for x,y in cs)
def clean(g,least):                      # valid at a tenth of a px, no slivers
    out=[]
    for p in polys(shapely.make_valid(shapely.set_precision(g,.1))):
        for q in polys(shapely.set_precision(p.buffer(-.05,join_style=2).buffer(.05,join_style=2),.1)):
            if q.area>=least: out.append(q)
    return out
def dp_(p,d=0): return ' '.join('M'+fm(r.coords[:-1],d)+' Z' for r in[p.exterior,*p.interiors])
G={i:[] for i in('tunnels','west-plain','east-plain','parradamo-tor','chasm')};old=[]
for t,a in els:
    i=a['id'];gr=grp[i]
    if gr in('tunnels','chasm'): G[gr].append(t);continue
    r=rings(a['d'])
    if a['data-layer']!='walls' : continue
    closed=a['d'].rstrip().endswith('Z')
    if closed: old.append((i,Polygon(r[0])));continue
    if i.startswith('ledge'): continue
    L=LineString(r[0]);parts=[l for l in lines(L.difference(obs)) if l.length>3]
    for j,l in enumerate(parts): G[gr].append(t.replace(a['d'],'M'+fm(l.coords)).replace(f'id="{i}"',f'id="{i}"' if j==0 else f'id="{i}.{j}"'))
side=lambda g:'west-plain' if g.centroid.x<930 else 'east-plain'
num=[500]
def nid(p=None):
    if p is not None:
        for e in old:
            if e[1].intersection(p).area>.5*min(e[1].area,p.area) and p.area<4*e[1].area: old.remove(e);return e[0]
    num[0]+=1;return f'wall-{num[0]}'
for a,p in P.items():
    for j,q in enumerate(clean(rnd(p).difference(obs).difference(zone.buffer(-1)),8)):
        G[a].insert(j,f'<path id="floor-{(100 if a[0]=="w" else 200)+j}" class="rm-f-floor_field" data-layer="floor-L0" d="{dp_(q,1)}"/>')
for p in polys(obs):
    ls=[p.exterior] if p.within(plain) else None
    if ls: G[side(p)].append(f'<path id="{nid(p)}" class="rm-s-wall" data-layer="walls" d="M{fm(p.exterior.coords[:-1])} Z"/>')
    else:
        for l in lines(LineString(p.exterior).intersection(plain)):
            if l.length>3: G[side(p)].append(f'<path id="{nid()}" class="rm-s-wall" data-layer="walls" d="M{fm(l.coords)}"/>')
    for r in p.interiors: G[side(p)].append(f'<path id="{nid()}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="M{fm(r.coords[:-1])} Z"/>')
n=0
for p in sorted((q for z in polys(torfloor.difference(obs)) for q in clean(z.simplify(.12),1.2)),key=lambda p:-p.area):
    p=Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>.5]);n+=1
    G['parradamo-tor'].append(f'<path id="floor-{300+n}" class="rm-f-floor_field" data-layer="floor-L0" d="{dp_(p,1)}"/>')
nm={'tunnels':'Tunnels','west-plain':'West Plain','east-plain':'East Plain','parradamo-tor':'Parradamo Tor','chasm':'Attohwa Chasm'}
out=src.split('</defs>')[0]+'</defs>\n'+''.join(f'<g id="{i}" data-name="{nm[i]}">\n'+'\n'.join(e)+'\n</g>\n' for i,e in G.items())+'</svg>\n'
open('out/drawing.svg','w').write(out)
print('tor pieces',n,'bytes',len(out),'zone',zone.bounds)
