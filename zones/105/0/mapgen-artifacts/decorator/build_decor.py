import re, math
from shapely.geometry import LineString
from shapely.ops import unary_union
A=[(755,1038),(752,1024),(745,1012),(730,1007),(721,995),(720,960),(720,900),(724,887),(735,880),(747,873),(752,860),(752,800),(756,789),(767,784),(860,784),(873,782),(879,770),(880,735),(884,724),(895,720),(925,720),(938,724),(944,738),(954,750),(970,752),(990,752),(1003,757),(1008,770),(1008,830),(1013,842),(1030,849),(1038,858),(1042,872),(1055,880),(1068,885),(1073,900),(1082,911),(1100,912),(1190,911),(1200,903),(1204,887),(1214,881),(1250,880),(1262,886),(1267,900),(1277,911),(1290,915),(1296,928),(1297,990),(1303,1003),(1320,1010),(1328,1020),(1334,1034),(1350,1043),(1359,1055),(1368,1068),(1382,1072),(1394,1067)]
B=[(1008,816),(1055,815),(1068,808),(1072,792),(1082,784),(1150,784),(1164,778),(1169,765),(1169,735),(1174,724),(1188,719),(1200,716)]
g=unary_union([LineString(l).buffer(3.5,cap_style=2,join_style=1,quad_segs=2) for l in(A,B)])
assert g.geom_type=='Polygon' , g.geom_type
def P(r): return 'M'+' L'.join('%g,%g'%(round(x*2)/2,round(y*2)/2) for x,y in list(r.coords)[:-1])+' Z'
road='<path id="road.downs" data-layer="decorations" class="rm-f-road" fill-rule="evenodd" d="%s"/>'%' '.join(P(r) for r in [g.exterior,*g.interiors])
def st(n,i,x,y,k=1,m=0):
    (ax,ay),(w,h)={'hill':((18,32),(36,34)),'tree':((22,50),(44,52))}[n]
    t=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if m else ''
    return '<use id="%s" data-layer="decorations" href="#rm-%s" x="%g" y="%g" width="%g" height="%g"%s/>'%(i,n,round(x-ax*k,1),round(y-ay*k,1),round(w*k,1),round(h*k,1),t)
E=[road]
H=[(1024,652,1),(996,680,.92),(1153,974,1),(1152,1008,.94),(1150,1040,1),(1120,1070,.9),(1247,1072,1.05),(1281,1076,.95),(1309,1096,.9),(1262,1106,1.08),(1220,1134,.93),(1284,1130,.95),(1251,1138,1)]
E+=[st('hill','hill.%d'%(i+1),*h,m=i%3==1) for i,h in enumerate(H)]
T=[(792,672,1.08),(912,676,.92),(729,746,.92),(822,958,1.05),(762,957,.92),(1047,792,.95),(1216,824,1.08),(1291,869,.95),(996,895,1.08),(1044,935,.95),(1236,955,.92)]
E+=[st('tree','tree.%d'%(i+1),*t,m=i%2) for i,t in enumerate(T)]
L=['<path id="arbor.trunk" data-layer="landmarks" class="rm-f-ink_deco" d="M555,686 L567,681 L572,674 L573,660 L576,657 L579,660 L580,674 L585,681 L597,686 L584,684 L579,681 L577,689 L573,682 L567,684 Z"/>',
'<path id="arbor.branches" data-layer="landmarks" class="rm-s-decoration" d="M574,661 L569,653 L570,646 M576,659 L577,648 L574,641 M577,648 L580,642 M578,661 L583,654 L582,647 M573,669 L564,665 L557,668 M564,665 L559,674 M579,669 L588,664 L596,667 M588,664 L594,673"/>']
J=['<path id="gatehouse.artisan.%s" data-layer="landmarks" class="rm-f-paper rm-s-building" d="%s"/>'%(n,'M'+' L'.join('%g,%g'%(1537+(a+b)*.7071,1092+(a-b)*.7071) for a,b in q)+' Z') for n,q in (('north',[(-5.5,5),(5.5,5),(5.5,8),(-5.5,8)]),('south',[(-5.5,-8),(5.5,-8),(5.5,-5),(-5.5,-5)]))]
R=['<path id="gatehouse.bolieevre.west" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1464.5,1287 L1467.5,1287 L1467.5,1297 L1464.5,1297 Z"/>',
'<path id="gatehouse.bolieevre.east" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1478.5,1287 L1481.5,1287 L1481.5,1297 L1478.5,1297 Z"/>']
def arrow(i,x,y,deg,n=26):
    c,q=math.cos(math.radians(deg)),math.sin(math.radians(deg))
    f=lambda a,b:'%.1f,%.1f'%(x+a*c-b*q,y+a*q+b*c)
    return ['<path id="%s.shaft" data-layer="decorations" class="rm-s-leader" d="M%s L%s"/>'%(i,f(0,0),f(n-14,0)),
     '<path id="%s.head" data-layer="decorations" class="rm-f-label" d="M%s L%s L%s L%s Z"/>'%(i,f(n,0),f(n-21,7.5),f(n-15,0),f(n-21,-7.5))]
L+=arrow('arrow.z2xa',926,866,45)+arrow('arrow.z2xe',966,983,135)
o=open('out/decor.svg').read()
def put(o,a,els):
    i=o.index('<g id="%s"'%a); j=o.index('>\n',i)+2; k=o.index('</g>',j)
    body=[l for l in o[j:k].splitlines() if 'water.sea' in l]
    return o[:j]+''.join(x+'\n' for x in body+els)+o[k:]
o=put(o,'downs',E+L); o=put(o,'jeuno-road',J); o=put(o,'rolanberry-road',R)
open('out/decor.svg','w').write(o)
