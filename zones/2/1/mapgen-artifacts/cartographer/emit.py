import json,pickle,re,shutil
from collections import defaultdict
from shapely.geometry import *
from shapely.geometry.polygon import orient
from shapely.ops import split,linemerge,unary_union
Q,kind=pickle.load(open('scratch/cov.pkl','rb'))
P=[]
for p,k in zip(Q,kind):
    if k!=3: P.append((p,k)); continue
    parts=[p]
    for zl,far in ((LineString([(738,1312),(766,1312)]),Point(785,1350)),(LineString([(1089,1500),(1089,1535)]),Point(1045,1488))):
        out=[]
        for q in parts: out+=list(split(q,zl).geoms)
        parts=out
    for q in parts:
        c=q.buffer(2).contains(Point(785,1350)) or q.buffer(2).contains(Point(1045,1488))
        P.append((q,4 if c else 3))
def rr(r):
    o=[]
    for x,y in r.coords:
        t=(round(x),round(y))
        if not o or o[-1]!=t:o.append(t)
    return o
R=[]
for p,k in P:
    R.append([[rr(p.exterior)]+[rr(i) for i in p.interiors],k])
# insert points of neighbours lying on an edge (after a split)
allpts={q for rs,_ in R for r in rs for q in r}
extra=[q for q in allpts if q[1]==1312 and q[0]<766 or q[0]==1089 and q[1]>1500]
area_of=[]
SEED=[('central-landing',(930,780)),('newtpool-bank',(898,1090)),('newtpool-south',(940,1240)),('south-landing',(1160,1300)),
 ('north-bank',(1060,650)),('north-east-bank',(1210,760)),('east-bank',(1380,1070)),('south-east-bank',(1500,1300)),('south-island',(1385,1200)),
 ('big-island',(1090,1050)),('north-island',(1160,960)),('small-island',(1230,1088)),('newtpool-islets',(977,1072)),('newtpool-islets',(945,1105)),
 ('river-banks',(1055,865)),('river-banks',(1055,1250))]
REACH={'central-landing','newtpool-bank','newtpool-south','south-landing'}
def name(p,k):
    if k in(3,4): return 'west-tunnels' if p.bounds[0]<1000 else 'south-tunnels'
    if k==1: return 'river'
    if k==0: return None
    return min(SEED,key=lambda s:p.distance(Point(s[1])))[0]
names=[name(Polygon(rs[0]),k) for rs,k in R]
E=defaultdict(list)
for i,(rs,k) in enumerate(R):
    for r in rs:
        for a,b in zip(r,r[1:]): E[frozenset((a,b))].append(i)
def cutedge(a,b):
    f=lambda c:all(c(*q) for q in(a,b))
    return (f(lambda x,y:y<=608) or f(lambda x,y:y>=1535) or f(lambda x,y:y>=1439 and x<1058) or f(lambda x,y:abs(x-1056)<=1 and 1421<=y<=1441 )
     or f(lambda x,y:abs(x-1440)<=1 and 1342<=y<=1377) or f(lambda x,y:abs(y-1376)<=1 and 1439<=x<=1458) or f(lambda x,y:abs(y-1344)<=1 and 1439<=x<=1473)
     or f(lambda x,y:abs(x-1472)<=1 and 1311<=y<=1345) or f(lambda x,y:abs(y-1312)<=1 and 1455<=x<=1473))
arcs=defaultdict(list); odd=0
for e,ow in E.items():
    a,b=tuple(e); ks={R[i][1]:i for i in ow}
    if cutedge(a,b): continue
    if 4 in ks: continue
    if 2 in ks and 3 in ks: continue
    if 2 in ks:
        lands=[i for i in ow if R[i][1]==2]
        arcs[('land',lands[0])].append(e)
    elif 3 in ks: arcs[('trail',ks[3])].append(e)
    elif 1 in ks: arcs[('coast',ks[1])].append(e)
# the end at (1040,1488) and (784,1352) belong to context
def merged(es):
    m=linemerge([LineString(sorted(e)) for e in es]) if len(es)>1 else LineString(sorted(es[0]))
    return [list(map(lambda q:(int(q[0]),int(q[1])),l.coords)) for l in getattr(m,'geoms',[m])]
def D(pts):
    c=pts[0]==pts[-1]
    q=pts[:-1] if c else pts
    return 'M'+' L'.join(f'{x},{y}' for x,y in q)+(' Z' if c else '')
G=defaultdict(list)
walk=json.load(open('walkable.geojson'))['features']
knolls=[]
for f in walk:
    g=shape(f['geometry'])
    if f['properties']['level']: continue
    for p in getattr(g,'geoms',[g]):
        for h in p.interiors:
            c=Polygon(h).centroid
            for q in((880,944),(976,1232),(1168,1328)):
                if c.distance(Point(q))<8:
                    knolls.append(rr(Polygon(h).buffer(1,join_style=2).simplify(1).exterior))
print('knolls',len(knolls),knolls)
PIER=[('central-landing',[(965,823),(976,812),(982,818),(971,829)]),('south-landing',[(1250,1284),(1274,1284),(1274,1292),(1250,1292)])]
landline={}
for (t,i),es in list(arcs.items()):
    if t=='land': landline[i]=merged(es)
floors=[]
pierwalls=defaultdict(list)
for i,(rs,k) in enumerate(R):
    if k in(0,1): continue
    n=names[i]
    rs=[list(r) for r in rs]
    for pn,pp in PIER:
        if pn==n and k==2 and Polygon(rs[0]).contains(Point(pp[0])):
            ls=LineString(rs[0]); A=LineString(pp[0:2]).intersection(ls); B=LineString([pp[3],pp[2]]).intersection(ls)
            print('pier',pn,A,B)
            a=(round(A.x),round(A.y)) ; b=(round(B.x),round(B.y))
            # rotate ring to begin after b, walk to a
            ring=rs[0][:-1]
            sa,sb=ls.project(A),ls.project(B)
            lo,hi=min(sa,sb),max(sa,sb); first,last=((a,b) if sa<sb else (b,a)); mid=[pp[1],pp[2]] if sa<sb else [pp[2],pp[1]]
            pr=[ls.project(Point(q)) for q in ring]; pr[0]=0
            new=[q for q,s in zip(ring,pr) if s<lo-.6]+[first]+mid+[last]+[q for q,s in zip(ring,pr) if s>hi+.6]
            rs[0]=new+[new[0]]
            G[n].append(('W',f'<path id="auto" class="rm-s-wall_built" data-layer="walls" d="{D([a,pp[1],pp[2],b])}"/>'))
            out=[]
            for l in landline[i]:
                L=LineString(l); 
                if L.distance(A)>1e-6: out.append(l); continue
                c=l[0]==l[-1]; pts=l[:-1] if c else l
                pr=[L.project(Point(q)) for q in pts]; pr[0]=0
                u,v=L.project(A),L.project(B); e1,e2=(a,b) if u<v else (b,a); lo,hi=min(u,v),max(u,v)
                h=[q for q,s in zip(pts,pr) if s<lo-.6]+[e1]; t=[e2]+[q for q,s in zip(pts,pr) if s>hi+.6]
                out+= [t+h] if c else [h,t]
            landline[i]=out
            floors.append((n,'floor-L0','rm-f-floor_built',D(pp+[pp[0]]),1))
    d=' '.join(D(r) for r in rs)
    if k==2:
        for h in knolls:
            if Polygon(rs[0]).contains(Point(h[0])):
                d+=' '+D(h); G[n].append(('W',f'<path id="auto" class="rm-s-wall" data-layer="walls" d="{D(h)}"/>'))
    floors.append((n,'context' if k==4 else 'floor-L0','rm-f-paper' if k in(3,4) else 'rm-f-floor_field',d,0))
floors.sort(key=lambda f:f[4])
for n,l,c,d,_ in floors:
    ev=' fill-rule="evenodd"' if d.count('Z')>1 else ''
    x=' data-covered="yes"' if l=='context' and 'tunnels' in n else ''
    G[n].insert(sum(1 for q in G[n] if q[0]=='F'),('F',f'<path id="auto" class="{c}" data-layer="{l}"{x}{ev} d="{d}"/>'))
for i,ls in landline.items():
    n=names[i]
    for l in ls: G[n].append(('W',f'<path id="auto" class="rm-s-wall" data-layer="walls"{"" if n in REACH else chr(32)+"data-unreached=" + chr(34)+"1"+chr(34)} d="{D(l)}"/>'))
for (t,i),es in arcs.items():
    if t=='land': continue
    for l in merged(es):
        if t=='coast' and LineString(l).length<5: continue
        G[names[i]].append(('W',f'<path id="auto" class="{"rm-s-trail" if t=="trail" else "rm-s-wall"}" data-layer="walls" d="{D(l)}"/>'))
# ledge of the terrace in the south of the Newtpool landing, from the wall
near=min((q for i,ls in landline.items() if names[i]=='newtpool-south' for l in ls for q in l),key=lambda q:Point(q).distance(Point(980,1295)))
print('ledge from',near)
G['newtpool-south'].append(('L',f'<path id="auto" class="rm-s-wall" data-layer="walls" d="{D([near,(977,1286),(976,1276),(973,1269),(965,1265),(955,1263),(946,1262)])}"/>'))
nb=[r for (r,k),n in zip(R,names) if n=='north-bank'][0][0]
e=sorted({q for q in nb if q[1]<=608}); print('north edge',e)
c=[e[0],(e[-1][0],608),(1005,600),(984,594),(981,584),(983,566),(947,566),(950,588)]
G['north-bank'].insert(1,('F',f'<path id="auto" class="rm-f-floor_field" data-layer="context" d="{D(c+[c[0]])}"/>'))
TITLE={'newtpool-bank':'Newtpool Bank','newtpool-south':'Newtpool, South Side'}
s=open('drawing.svg').read(); head=s[:s.rindex('</svg>')]
fc=wc=lc=0; body=''
order=['river']+[n for n in dict.fromkeys(x[0] for x in SEED)]+['west-tunnels','south-tunnels']
for n in order:
    body+=f'<g id="{n}" data-name="{TITLE.get(n,n.replace("-"," ").title())}">\n'
    for t,x in G[n]:
        if t=='F': fc+=1; i=f'floor-{fc}'
        elif t=='L': lc+=1; i=f'ledge-{lc}'
        else: wc+=1; i=f'wall-{wc}'
        body+=x.replace('id="auto"',f'id="{i}"')+'\n'
    body+='</g>\n'
open('out/drawing.svg','w').write(head+body+'</svg>\n')
print(fc,wc)
