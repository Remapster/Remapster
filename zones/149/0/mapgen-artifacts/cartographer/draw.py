import numpy as np,shapely,re,sys
from collections import defaultdict
from scipy import ndimage as nd
from shapely.geometry import box,Polygon,LineString,MultiLineString
from shapely.ops import linemerge
sys.argv=['x']
z=np.load('scratch/lab.npz'); h=z['h']; H,W=h.shape;K=2;X0,Y0=440,640
hz=np.nan_to_num(h,nan=30.)
yy,xx=np.mgrid[0:H,0:W]; X=X0+xx/K;Y=Y0+yy/K
B=lambda a,b,c,d:(X>=a)&(X<c)&(Y>=b)&(Y<d)
def disk(r):
    r=int(r*K);y,x=np.ogrid[-r:r+1,-r:r+1];return x*x+y*y<=r*r
opn=lambda m,r:nd.binary_opening(m,disk(r)); cls=lambda m,r:nd.binary_closing(m,disk(r))
def big(m,a):
    l,n=nd.label(m); s=nd.sum(m,l,range(n+1)); return (s>=a*K*K)[l]&m
def fillh(m,a):
    return m|((~m)&~big(~m,a))
main,terr,top,ch,allb,pond=[z[k].copy() for k in('main','terr','top','ch','allb','pond')]
MAIN,TERR,TOP,RIV,BEACH,TRENCH,POND,WELL,CTX=1,2,3,4,5,6,7,8,9
import json
from PIL import Image as I2
_j=json.load(open('heightmap.under.json'))['height'];_a=np.asarray(I2.open('heightmap.under.webp').convert('RGBA'))[Y0*2:Y0*2+H,X0*2:X0*2+W];hu=_j['min']+_a[...,0]/255*(_j['max']-_j['min']); hu[_a[...,3]==0]=0
# tunnels off; bridges off
tun=B(912,943,936,980)|B(1040,1393,1066,1430)|B(1234,1201,1256,1235)|B(1395,850,1424,872)
main&=~tun; terr&=~tun
br=B(1048,850,1065,872)|B(796,1048,806,1064)|B(1113,1050,1129,1062)|B(1177,1235,1193,1258)
main&=~br; terr&=~br; ch|=br
L=np.zeros((H,W),np.uint8)
river=ch&~main&~terr&~top
be=(nd.gaussian_filter((allb&river).astype(float),1.5*K)>.5)&river
be=big(opn(be,2),130)
L[river]=RIV; L[be]=BEACH
L[opn(cls(main,1.5),1.5)]=MAIN; terr&=~B(1236,1036,1266,1054); L[opn(cls(terr,1.5),1.5)&~(L==MAIN)]=TERR; L[B(1240,1036,1262,1054)&(hz<30)]=MAIN
top&=~((X<1032)&(Y>1052)&(Y<1100)&~(hu>6.5)); t=opn(cls(top,2),1.5); t=nd.binary_fill_holes(t); L[t]=TOP
hill=B(1000,1005,1095,1112)
enc=hill&nd.binary_fill_holes(np.isin(L,(2,3)))&~np.isin(L,(1,2,3,4,5))
tr=big(opn(enc&(hz<2.6),1.2),60); tr=nd.binary_dilation(tr,disk(2))&~(L==TOP); L[tr]=TRENCH
L[pond]=POND
for k in 'nwser': L[opn(z['well_'+k],1)]=WELL
# clip the river at its fences
cut=(B(955,640,1016,760)|B(440,880,521,960)); L[cut&np.isin(L,(RIV,BEACH))]=0
# the whole ground, gaps closed, given to the nearest label
U=L>0
U=fillh(cls(U,2.5),400)&~tun&~cut
U=opn(U,1.5); U=big(U,200)
idx=nd.distance_transform_edt(L==0,return_distances=False,return_indices=True)
L=np.where(U,L[tuple(idx)],0)
# majority smoothing
def smooth(L,s):
    best=np.full(L.shape,-1.);o=L.copy()
    for k in range(0,10):
        g=nd.gaussian_filter((L==k).astype(np.float32),s*K); m=g>best; o[m]=k;best[m]=g[m]
    return o
tm=L==TRENCH
L=smooth(L,1.0)
for k in range(1,10):
    m=L==k; bad=m&~big(m,120 if k not in(TRENCH,WELL) else 40)
    if bad.any():
        idx=nd.distance_transform_edt(bad,return_distances=False,return_indices=True); L=np.where(bad,L[tuple(idx)],L)
# way out to Jugner Forest
c=np.isin(nd.label((hz<1.5)&B(1285,784,1345,829))[0],[nd.label((hz<1.5)&B(1285,784,1345,829))[0][int((822-Y0)*K),int((1312-X0)*K)]])
print('ctx',c.sum()/4)
L[(opn(cls(c,1),1))&B(1285,784,1329,829.5)]=CTX
from PIL import Image as I3,ImageDraw as D3
def poly(p,k):
    im=I3.new('L',(W,H)); D3.Draw(im).polygon([((x-X0)*K,(y-Y0)*K) for x,y in p],fill=1); L[np.asarray(im)>0]=k
poly([(919,942),(930,942),(931,979),(918,979)],CTX)
poly([(1047,1391),(1058,1391),(1059,1428),(1046,1428)],CTX)
poly([(1239,1200),(1250,1200),(1251,1226),(1238,1226)],CTX)
poly([(1427,855),(1427,866),(1390,867),(1390,854)],CTX)

np.save('scratch/L.npy',L)
# polygons
polys=[];labs=[]
for k in range(1,10):
    l,n=nd.label(L==k)
    for i,sl in enumerate(nd.find_objects(l),1):
        m=l[sl]==i; bs=[]
        for r in range(m.shape[0]):
            d=np.diff(np.concatenate(([0],m[r].astype(np.int8),[0])))
            for s,e in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]):
                y=sl[0].start+r;x=sl[1].start
                bs.append(box(X0+(x+s)/K,Y0+y/K,X0+(x+e)/K,Y0+(y+1)/K))
        p=shapely.union_all(bs)
        for q in (p.geoms if hasattr(p,'geoms') else [p]): polys.append(q);labs.append(k)
S=shapely.coverage_simplify(np.array(polys),3.6)
S=[shapely.transform(p,np.round) for p in S]
seg=defaultdict(list)
for i,p in enumerate(S):
    for r in [p.exterior,*p.interiors]:
        c=[tuple(map(int,q)) for q in r.coords]
        for a,b in zip(c,c[1:]):
            if a!=b: seg[tuple(sorted((a,b)))].append(i)
import pickle; pickle.dump((S,labs,dict(seg)),open('scratch/cov.pkl','wb'))
from collections import Counter
print(Counter(tuple(sorted(labs[i] for i in v)) for v in seg.values()))
for i,(p,k) in enumerate(zip(S,labs)): print(i,k,round(p.area),[int(v) for v in p.bounds],len(p.interiors),p.is_valid,len(p.exterior.coords))

name={}
def group(i):
    p=S[i];c=p.representative_point();k=labs[i];b=p.bounds
    if k==1: return 'north-west' if b[0]<700 and b[1]<800 else 'north-pool' if b[3]<800 else 'east' if b[2]>1400 else 'south-west'
    if k==2: return 'abbey-hill' if b[0]<1100 else 'devils-finger-way'
    if k in(3,6): return 'abbey-hill'
    if k==9: return 'cavern-mouths' if b[1]>=840 else 'east'
    if k==7: return 'east'
    return 'river'
def hd(a,b,i):
    p=S[i];m=np.array([(a[0]+b[0])/2,(a[1]+b[1])/2]);d=np.array([b[1]-a[1],a[0]-b[0]],float);d/=np.hypot(*d) or 1
    q=m+4*d
    if not p.contains(shapely.Point(q)): q=m-4*d
    return hz[int(np.clip((q[1]-Y0)*K,0,H-1)),int(np.clip((q[0]-X0)*K,0,W-1))]
G=defaultdict(list)
for (a,b),v in seg.items():
    ks=sorted((labs[i],i) for i in v); k=tuple(x for x,_ in ks)
    if len(k)>2: print('odd',a,b,k); continue
    if len(k)==1:
        if k[0]==9: continue
        if k[0] in(4,5) and (a[0]==b[0]) and (abs(a[0]-1016)<3 and a[1]<760 or abs(a[0]-521)<3 and a[1]<960): continue
        G[(group(ks[0][1]) if k[0]!=8 else 'wells','rm-s-wall','o')].append((a,b))
    elif k[1]==9 or (len(v)==2 and k[0]==k[1]): continue
    else:
        g=group(ks[0][1])
        if 5 in k and k!=(5,8):
            if k==(4,5): G[('river','rm-s-water_edge','b')].append((a,b))
            else: G[(g,'rm-s-wall','b')].append((a,b))
        else: G[(g,'rm-s-wall','k%d%d'%k)].append((a,b))
out=defaultdict(list)
UP=shapely.union_all([Polygon([tuple(map(float,t.split(','))) for t in re.findall(r'-?\d+,-?\d+',e)]) for _,e in json.load(open('scratch/l1.json')) if 'floor-L1' in e])
def d(c,close): 
    return 'M'+' L'.join('%d,%d'%q for q in (c[:-1] if close else c))+(' Z' if close else '')
cnt=0
CX=shapely.union_all([p for p,k in zip(S,labs) if k==9]).buffer(-1.5).buffer(3.5,join_style=2)
for (g,cl,t),sg in G.items():
    m=linemerge(MultiLineString(sg)); 
    for l in (m.geoms if hasattr(m,'geoms') else [m]):
        c=[tuple(map(int,q)) for q in l.coords]
        klass=cl
        if t in('k14',):
            hh=[hd(a,b,next(i for i in seg[tuple(sorted((a,b)))] if labs[i]!=4)) for a,b in zip(c,c[1:])]
            print(g,c[0],c[-1],round(l.length),np.round(hh,1)); 
            if np.median(hh)<-2.2: klass='rm-s-water_edge'
        pre='ledge' if t in('k17','k12','k23','k26','k36') else 'wall'
        l=l.difference(CX); hid=l.intersection(UP); vis=l.difference(UP)
        for part,lay in ((vis,'walls'),(hid,'walls-hidden')):
            for q in (part.geoms if hasattr(part,'geoms') else [part]):
                if q.is_empty or q.geom_type!='LineString' or q.length<4: continue
                c=[tuple(int(round(v)) for v in w) for w in q.coords]; c=[w for n,w in enumerate(c) if n==0 or w!=c[n-1]]
                if len(c)<2: continue
                cnt+=1
                out[g].append((1,f'<path id="{pre}-{900+cnt}" class="{klass}" data-layer="{lay}" d="{d(c,c[0]==c[-1])}"/>'))
for i,(p,k) in enumerate(zip(S,labs)):
    if k in(4,7,8): continue
    dd=' '.join(d([tuple(map(int,q)) for q in r.coords],True) for r in [p.exterior,*p.interiors])
    ex=''
    if k==9: ex=' data-covered="no"' if p.bounds[1]<840 else ' data-covered="yes"'
    out[group(i)].append((0,f'<path id="floor-{i+1}" class="rm-f-floor_field" data-layer="{"context" if k==9 else "floor-L0"}"{ex} fill-rule="evenodd" d="{dd}"/>'))
L1=json.load(open('scratch/l1.json'))
for g,el in L1: out[g].append((2,el))
names={'north-west':'North-west camp','north-pool':'North pool','east':'East camps','south-west':'South-west camps','abbey-hill':'Abbey hill',"devils-finger-way":"Way to Devil's Finger",'cavern-mouths':'Tunnels to Monastic Cavern','river':'River','wells':'Wells'}
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
for g in names:
    head+=f'<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(e for _,e in sorted(out[g],key=lambda t:t[0]))+'\n</g>\n'
open('out/drawing.svg','w').write(head+'</svg>\n')
from PIL import Image,ImageDraw
Z=2;im=Image.new('RGB',((1620-440)*Z,(1480-640)*Z),'white');d=ImageDraw.Draw(im)
col={1:(234,200,131),2:(200,230,130),3:(250,170,100),4:(140,165,190),5:(190,185,120),6:(120,90,60),7:(90,110,170),8:(40,40,110),9:(240,150,190)}
for p,k in sorted(zip(S,labs),key=lambda t:-t[0].area):
    d.polygon([((x-440)*Z,(y-640)*Z) for x,y in p.exterior.coords],fill=col[k])
    for r in p.interiors: d.polygon([((x-440)*Z,(y-640)*Z) for x,y in r.coords],fill='white')
for p,k in sorted(zip(S,labs),key=lambda t:-t[0].area)[1:]:
    for r in p.interiors:
        pass
for (a,b),v in seg.items():
    d.line([((x-440)*Z,(y-640)*Z) for x,y in(a,b)],fill=(60,30,10),width=3 if len(v)==1 else 2)
im.save('scratch/cov.png')
