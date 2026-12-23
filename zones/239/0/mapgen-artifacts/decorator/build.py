import re,math
import numpy as np
from lxml import etree
from PIL import Image
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
S='{http://www.w3.org/2000/svg}'
def subs(d):
    out=[]
    for s in d.split('M')[1:]:
        p=[tuple(map(float,x.split(','))) for x in re.findall(r'-?[\d.]+,-?[\d.]+',s)]
        if 'Z' in s: p.append(p[0])
        out.append(p)
    return out
el={e.get('id'):e for e in etree.parse('drawing.svg').iter(S+'path')}
P={k:subs(e.get('d')) for k,e in el.items()}
def poly(k): return Polygon(P[k][0]).buffer(0)
floors=[]
for k,e in el.items():
    if k.startswith('floor') and e.get('data-layer','').startswith('floor-L'):
        q=None
        for r in P[k]:
            r=Polygon(r).buffer(0); q=r if q is None else q.symmetric_difference(r)
        floors.append(q)
F=unary_union(floors)
lines=unary_union([LineString(p) for k,e in el.items() if k.startswith('wall') for p in P[k]])
tw=poly('wall-t243b7')
free=box(380,150,1660,1800).difference(unary_union([F.buffer(2.5),lines.buffer(2.5),tw]))
im=np.asarray(Image.open('water.webp').convert('RGBA')); sc=im.shape[0]/2048
print(im.shape,np.unique(im.reshape(-1,4),axis=0)[:6])
a=im[...,3]>128 
keep=[]
for g in free.geoms:
    x0,y0,x1,y1=[int(v) for v in g.bounds]
    from shapely import contains_xy
    X,Y=np.meshgrid(np.arange(x0,x1+1,3),np.arange(y0,y1+1,3)); m=contains_xy(g,X,Y); wet=m.any() and a[Y[m],X[m]].mean()>.5
    outer=g.area>800000 or g.bounds[0]<=381
    if g.area>300: print(round(g.area),[round(v) for v in g.bounds],wet,outer)
    if g.bounds[0]>381 and g.bounds[2]<1659 and g.bounds[1]>151 and g.bounds[3]<1799 and wet and g.area>60: keep.append(g)
W=unary_union([g.buffer(2.5) for g in keep]).difference(F)
i1=[(1208,270),(1250,274),(1256,292),(1262,316),(1258,344),(1246,354),(1224,360),(1210,382),(1200,368),(1176,364),(1175,344),(1178,318),(1190,296)]
i2=[(1322,404),(1336,408),(1348,402),(1374,420),(1384,452),(1364,476),(1348,500),(1326,500),(1310,492),(1314,464),(1308,440),(1309,416)]
W=W.difference(unary_union([Polygon(i1),Polygon(i2)])).simplify(.5)
def ring(r): return 'M'+' L'.join(f'{round(x,1):g},{round(y,1):g}' for x,y in list(r.coords)[:-1])+' Z'
def d(g): return ' '.join(ring(r) for q in getattr(g,'geoms',[g]) if q.area>1 for r in [q.exterior,*q.interiors])
adds={}
def add(ar,x): adds.setdefault(ar,[]).append(x)
def path(i,layer,cls,dd): return f'<path id="{i}" data-layer="{layer}" class="{cls}" fill-rule="evenodd" d="{dd}"/>'
W=list(getattr(W,'geoms',[W]))
from shapely.geometry import MultiPolygon
add('shore',path('water-north-lake','water','WATER',d(MultiPolygon([g for g in W if g.centroid.y<1350]))))
add('shore',path('water-south-lake','water','WATER',d(MultiPolygon([g for g in W if g.centroid.y>=1350]))))
for n,i in (('north',i1),('south',i2)):
    add('shore',path('lake-islet-'+n,'decorations','rm-s-decoration',ring(Polygon(i).exterior)))
M={401:('manor-isle-west',[P['wall-t66439'][0],[(638,854),(613,862),(609,878),(616,874),(642,866)]],(646,883),'M616,874 L640.9,866.4 M630,912 L651.3,900.2'),
402:('manor-isle-west',[P['wall-t04a88'][0],[(679,590),(673,582),(690,585),(705,603),(696,609)]],(681,621),'M679,590 L695.4,608 M648,616 L667.6,633'),
403:('hero-isle',[P['wall-t1fe64'][0],[(959,358),(971,352),(971,385),(959,385)]],(942,384),'M926,358 L924,384 M959,358 L959.5,384'),
404:('manor-isle-east',[P['wall-tc72ef'][0],[(1362,609),(1355,601),(1370,585),(1386,582),(1381,590)]],(1376,621),'M1381,590 L1363,608 M1408,617 L1388.7,633.7'),
405:('manor-isle-east',[P['wall-tf502f'][0],[(1415,950),(1441,956),(1443,946),(1416,941)]],(1420.5,923),'M1443,946 L1417,941 M1449,908 L1423.8,905.3'),
406:('manor-isle-east',[[(1404,744),(1460,744),(1468,753),(1468,774),(1419,774),(1404,766)]],None,None)}
room={401:26,402:27,403:28,404:29,405:30,406:31}
nm={401:'koru-moru',402:'yoran-oran',403:'hero-house',404:'zonpa-zippa',405:'shantotto',406:'consulate'}
for r,(ar,ex,c,bay) in M.items():
    g=unary_union([Polygon(P[f'floor-{room[r]}'][0]).buffer(0)]+[Polygon(q).buffer(0) for q in ex]).buffer(.6,join_style=2).buffer(-.6,join_style=2)
    if g.geom_type!='Polygon': print('multi',r,[q.area for q in g.geoms])
    add(ar,path(nm[r],'landmarks','rm-f-building',d(g.buffer(-1.6,join_style=2).difference(lines.buffer(1.6)))))
    if c: add(ar,f'<circle id="{nm[r]}-turret" data-layer="landmarks" class="rm-s-building" cx="{c[0]}" cy="{c[1]}" r="18"/>')
    if bay: add(ar,f'<path id="{nm[r]}-bay" data-layer="landmarks" class="rm-s-decoration rm-c-ink" d="{bay}"/>')
add('manor-isle-east',path('consulate-court','landmarks','rm-s-decoration','M1464,779 L1438,779 L1438,813 L1464,813'))
add('manor-isle-east','<path id="consulate-porch" data-layer="decorations" class="rm-s-decoration" d="M1404,770 A34,34 0 0 0 1404,824"/>')
add('heavens-tower',path('heavens-tower-core','landmarks','rm-f-building',d(tw.difference(box(1012,806,1036,900)).buffer(-1.6,join_style=2))))
add('heavens-tower','<path id="tower-causeway" data-layer="decorations" class="rm-s-detail" d="M975,888 L988,930 L988,1221 M1073,886 L1060,930 L1060,1224"/>')
add('residential-road','<path id="residential-facade" data-layer="decorations" class="rm-s-decoration" d="M313,1592 L313,1628 L303,1634 L313,1642 L313,1650 M313,1678 L313,1686 L303,1693 L313,1700 L313,1734"/>')
import subprocess
t=subprocess.check_output(['git','show','HEAD:out/decor.svg'],text=True) if 0 else open('decor.svg').read()
t=''.join(l for l in t.splitlines(True) if 'data-layer=' not in l)
for ar,xs in adds.items():
    t=re.sub(rf'(<g id="{ar}"[^>]*>\n)',lambda m:m[1]+'\n'.join(xs)+'\n',t)
open('out/decor.svg','w').write(t.replace('WATER','rm-f-pond'))
