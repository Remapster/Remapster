import sys;sys.path.insert(0,'scratch')
from build import *
import re
def vis(p,thr=22):
    p=list(p)
    while len(p)>3:
        ar=[abs((p[i][0]-p[i-1][0])*(p[i+1][1]-p[i-1][1])-(p[i+1][0]-p[i-1][0])*(p[i][1]-p[i-1][1]))/2 for i in range(1,len(p)-1)]
        k=min(range(len(ar)),key=ar.__getitem__)
        if ar[k]>=thr: break
        del p[k+1]
    return p
# passages: name, axis, value, range on the other axis, direction out
PA=[('north','y',576,(870,930),(0,-1)),('nw','y',704,(610,670),(0,-1)),('w','y',960,(610,670),(0,-1)),('sw','x',704,(1250,1305),(-1,0)),
    ('ne','x',1344,(870,920),(1,0)),('e','x',1344,(1125,1175),(1,0)),('s1','y',1472,(870,925),(0,1)),('s2','y',1472,(1125,1180),(0,1))]
corner={'c1':(1180,979),'c2':(978,1178),'d1':(1197,1006),'d2':(1006,1197)}
def rnd(p): return (int(round(p[0])),int(round(p[1])))
def arcs(G,cs):
    ring=[rnd(p) for p in G.simplify(.3).exterior.coords[:-1]]
    marks={}
    for n,ax,v,(lo,hi),_ in PA:
        k,o=(0,1) if ax=='x' else (1,0)
        idx=[i for i,p in enumerate(ring) if abs(p[k]-v)<=1 and lo<=p[o]<=hi]
        if len(idx)<2: continue
        idx.sort(key=lambda i:ring[i][o]); 
        for i,s in((idx[0],'lo'),(idx[-1],'hi')):
            q=list(ring[i]);q[k]=v;ring[i]=tuple(q);marks[i]=(n,s)
    for c in cs:
        i=min(range(len(ring)),key=lambda i:(ring[i][0]-corner[c][0])**2+(ring[i][1]-corner[c][1])**2);marks[i]=(c,'')
        print(c,ring[i])
    ks=sorted(marks);out=[]
    for a_,b_ in zip(ks,ks[1:]+[ks[0]+len(ring)]):
        pts=[ring[i%len(ring)] for i in range(a_,b_+1)]
        ma,mb=marks[a_],marks[b_%len(ring)]
        out.append((ma,mb,vis(pts) if ma[0]!=mb[0] else [pts[0],pts[-1]]))
    return out
AA,BB=arcs(A,['c1','c2']),arcs(B,['d1','d2'])
names={}
def d(p,z=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if z else '')
IDS={('north','ne'):'acef5',('ne','c1'):'f4bd4',('c2','sw'):'0724e',('sw','w'):'ffb4c',('w','nw'):'a784a',('nw','north'):'6d75a',
     ('e','d1'):'f625e',('d2','s1'):'0a917',('s1','s2'):'adde1',('s2','e'):'c3cad'}
walls={'a':[],'b':[]};rims=[];opens={};fl={}
for key,L in(('a',AA),('b',BB)):
    ring=[]
    for ma,mb,p in L:
        ring+=p[:-1]
        if ma[0]==mb[0]: opens[ma[0]]=p;continue
        t=IDS.get((ma[0],mb[0])) or IDS.get((mb[0],ma[0]))
        if t: walls[key].append((t,p))
        else: rims.append((ma[0],mb[0],p)); print('rim',ma,mb,len(p))
    fl[key]=ring; print(key,Polygon(ring).is_valid,len(ring))
r1,r2=rims
A_=r1[2] if r1[0]=='c1' else r1[2][::-1]      # c1 .. c2
B_=r2[2] if r2[0]=='d2' else r2[2][::-1]      # d2 .. d1
hole=A_+[(990,1184),(1000,1191)]+B_+[(1191,1000),(1184,990)]
print('hole',Polygon(hole).is_valid)
def pit(i): return vis(T[i]+[T[i][0]],9)[:-1]
o=[]
W=lambda i,p,extra='',z=False:o.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls"{extra} d="{d(p,z)}"/>')
F=lambda i,p,l='floor-L0':o.append(f'<path id="{i}" class="rm-f-floor_field" data-layer="{l}" d="{d(p,True)}"/>')
o.append('<g id="passages" data-name="Passages">')
for k,(n,ax,v,_,dr) in enumerate(PA):
    a_,b_=opens[n];q=lambda p:(p[0]+44*dr[0],p[1]+44*dr[1])
    F('floor-%d'%(11+k),[a_,b_,q(b_),q(a_)],'context')
o.append('</g>')
for key,g,nm,pi,hu,n in(('a','caves-northwest','North-west caves','38a64','54279',1),('b','caves-southeast','South-east caves','fbbfe','d5a7f',2)):
    o.append(f'<g id="{g}" data-name="{nm}">');F(f'floor-{n}',fl[key]);F(f'floor-{n+2}',T[hu][:])
    for t,p in walls[key]: W('wall-t'+t,p)
    W('ledge-t'+pi,pit(pi),PIT,True) if (PIT:=(' '+sys.argv[1] if len(sys.argv)>1 else '')) or 1 else 0
    W('wall-t'+hu,T[hu],' data-unreached="1"',True);o.append('</g>')
o.append('<g id="shaft" data-name="Shaft">');W('wall-1',hole,' data-hole="1"',True);o.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(o)+'\n</svg>'))
