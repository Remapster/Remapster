import sys; sys.path.insert(0,'.')
import numpy as np, shapely, measure as M
from shapely.geometry import Point, Polygon, box
from scipy import ndimage as nd
U0,V0=432,336
D,TOL=2.0,1.1
c=np.load('scratch/m10.npy')
b=~c
def ball(m,r): return nd.distance_transform_edt(~m)<=r
def ero(m,r): return nd.distance_transform_edt(m)>r
bo=ball(ero(b,8*4),8*4+1)&b
for x0,y0,x1,y1 in [(900,808,934,834),(1430,680,1455,725),(535,850,582,877)]:
    s=np.s_[(y0-V0)*4:(y1-V0)*4,(x0-U0)*4:(x1-U0)*4]; b[s]=bo[s]
lr,_=nd.label(b)
rk=np.zeros_like(b)
for rx,ry in [(927,671),(935,665),(824,806),(833,814),(650,1031),(678,1173),(951,1593)]:
    l=lr[(ry-V0)*4,(rx-U0)*4]; assert l,(rx,ry); assert (lr==l).sum()<16*600; rk|=lr==l
b=ero(b,D*4)|ero(rk,0.5*4)                       # the line lies at the foot of the steep rock, 2 px past the bend
g=nd.gaussian_filter((~b).astype(float),4)>0.5
lab,n=nd.label(g); big=np.argmax(np.bincount(lab.ravel())[1:])+1; g=lab==big
p=M.mask_polygon(g,4,(U0,V0))
if p.geom_type!='Polygon': p=max(p.geoms,key=lambda q:q.area)
def simp(r):
    q=shapely.simplify(Polygon(r),TOL)
    return [(round(x),round(y)) for x,y in q.exterior.coords[:-1]]
rings=[simp(p.exterior)]; kept=[]
rocks=[(927,671),(935,665),(824,806),(833,814),(650,1031),(678,1173),(951,1593)]
for h in p.interiors:
    q=Polygon(h); ctr=q.representative_point()
    rock=any(q.distance(Point(r))<3 for r in rocks)
    if q.area>1500 or rock: rings.append(simp(h)); kept.append((round(ctr.x),round(ctr.y),round(q.area),rock))
print(len(rings),[len(r) for r in rings]); print(kept)
P=Polygon(rings[0],rings[1:]); print('valid',P.is_valid,shapely.is_valid_reason(P),P.area)
import re
br=open('brief.md').read()
for nme,x,y in re.findall(r'^\| (\w+) \| \((\d+), (\d+)\) \|$',br,re.M):
    if not P.contains(Point(int(x),int(y))): print('OUT',nme,x,y,round(P.distance(Point(int(x),int(y))),1))
# walls by area: the pass is south and east of these mouths
passp=Polygon([(780,1352),(850,1352),(850,1290),(1100,1200),(1208,1118),(1290,1118),(1330,1100),(1700,1100),(1700,1800),(780,1800)])
def d(r,z=True): return 'M'+' L'.join(f'{x},{y}' for x,y in r)+(' Z' if z else '')
out={'highlands':[], 'aulgung-pass':[]}; k=0
for i,r in enumerate(rings):
    ins=[passp.contains(Point(q)) for q in r]
    if all(ins) or not any(ins): segs=[(ins[0],d(r))]
    else:
        s=next(j for j in range(len(r)) if ins[j]!=ins[j-1]); r=r[s:]+r[:s]; ins=ins[s:]+ins[:s]
        segs=[];a=0
        for j in range(1,len(r)+1):
            if j==len(r) or ins[j]!=ins[a]: segs.append((ins[a],d((r+r[:1])[a:j+1],False))); a=j
    for w,dd in segs:
        k+=1; out['aulgung-pass' if w else 'highlands'].append(f'<path id="wall-{k}" data-layer="walls" class="rm-s-wall" d="{dd}"/>')
fl=f'<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" fill-rule="evenodd" d="{" ".join(d(r) for r in rings)}"/>'
t=open('drawing.svg').read().replace('</svg>','')
t+='<g id="highlands" data-name="Konschtat Highlands">\n'+fl+'\n'+'\n'.join(out['highlands'])+'\n</g>\n<g id="aulgung-pass" data-name="Aulgung Pass">\n'+'\n'.join(out['aulgung-pass'])+'\n</g>\n</svg>\n'
open('out/drawing.svg','w').write(t); print(k,'walls')
