import sys;sys.path.insert(0,'scratch')
from trees import *
from shapely.ops import unary_union
WU=unary_union([l for _,l in W])
F={int(j):t for j,t in json.load(open('scratch/fit.json')).items()}
F.update({5:(1145,806.5,.9),6:(1118,778.5,.9),11:(990,841,.9),21:(968,1263,.9),22:(986,1290,.9)})
drop=[14,24]
new=dict(T)
for i in drop: del new[i]
mv=[i for i in new if road.distance(B[i])<1 or i in (8,22)]
for i in mv: new[i]=tuple(F[i])
for i in mv:
    x,y,_=new[i]
    for k in (1.05,1,.95):
        b=body(x,y,k)
        if road.distance(b)>=2 and WU.distance(b)>=3 and all(b.distance(body(*t))>2 for j,t in new.items() if j!=i): new[i]=(x,y,k);break
s=S
f=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
for i in drop: s,n=re.subn(rf'<use id="cypress-{i}"[^>]*/>\n','',s);assert n==1
for i in mv:
    x,y,k=new[i];flip=f' transform="translate({f(2*x)} 0) scale(-1 1)"' if i%2 else ''
    s,n=re.subn(rf'<use id="cypress-{i}"[^>]*/>',f'<use id="cypress-{i}" data-layer="decorations" href="#rm-conifer" x="{f(x-16*k)}" y="{f(y-54*k)}" width="{f(32*k)}" height="{f(56*k)}"{flip}/>',s);assert n==1
open('out/decor.svg','w').write(s);print('moved',mv)
for i,t in new.items():
    b=body(*t);r=road.distance(b);w=WU.distance(b)-1.5;o=[j for j,u in new.items() if j>i and body(*u).intersects(b)]
    if i in mv or r<1 or w<0 or o: print(i,t,'road',round(r,1),'wall',round(w,1),o)
