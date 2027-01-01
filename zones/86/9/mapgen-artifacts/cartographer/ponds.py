import re
from shapely.geometry import Polygon
from shapely.ops import unary_union
F='out/drawing.svg'; s=open(F).read()
P=lambda t:[tuple(map(int,p.split(','))) for p in t.split()]
D=lambda p,z=False:'M'+' L'.join('%d,%d'%(x,y) for x,y in p)+(' Z' if z else '')
# wall points added where a shore meets a wall: id, after, new
for i,a,b,n in [('wall-t33da4','907,1046','915,1039','910,1043'),('wall-t33da4','870,1059','880,1054','876,1056'),
              ('wall-t281ea','866,1066','870,1059','868,1062'),('wall-t1598d','914,1056','923,1054','917,1055'),
              ('wall-t1598d','878,1072','884,1066','882,1068'),('wall-t1598d','874,1079','878,1072','877,1074')]:
    def put(m):
        t=m[0]; o=f'L{a} L{b}' if f'L{a} L{b}' in t else f'M{a} L{b}'
        assert o in t,(i,a); return t.replace(o,o.replace(f' L{b}',f' L{n} L{b}'))
    s,k=re.subn(rf'<path id="{i}"[^>]*>',put,s); assert k==1
    m=re.search(r'<path id="floor-1"[^>]*>',s)[0]
    f=f'{a} L{b}'; r=f'{b} L{a}'
    assert (f in m)+(r in m)==1,(a,b,f in m,r in m)
    s=s.replace(m,m.replace(f,f'{a} L{n} L{b}').replace(r,f'{b} L{n} L{a}'))
sh={'ne-w':'1163,909 1163,924 1165,928 1171,930 1177,931','ne-e':'1175,903 1174,907 1176,913 1180,922',
'w1-e':'915,1039 921,1043 924,1048 923,1054','w1-w':'910,1043 913,1048 917,1055',
'w2-e':'876,1056 879,1063 882,1068','w2-w':'868,1062 870,1067 877,1074'}
ponds=[P(sh['ne-w'])+P('1180,922')+P(sh['ne-e'])[::-1][1:]+P('1170,906'),
 P(sh['w1-e'])+P(sh['w1-w'])[::-1],
 P(sh['w2-e'])+P('878,1072')+P(sh['w2-w'])[::-1]+P('870,1059')]
m=re.search(r'(<path id="floor-1"[^>]* d=")([^"]*)("/>)',s)
rings=[P(x.replace('L','')) for x in re.findall(r'M([^MZ]*)Z',m[2])]
outer=max(rings,key=lambda r:Polygon(r).area)
fl=Polygon(outer,[r for r in rings if r is not outer])
assert fl.is_valid
for p in ponds:
    q=Polygon(p); assert q.is_valid; print('pond',D(p,1),q.area/2.56, 'outside floor',q.difference(fl).area)
    fl=fl.difference(q)
out=[]
for g in sorted(getattr(fl,'geoms',[fl]),key=lambda g:-g.area):
    print('piece',g.area,g.bounds)
    if g.area<2: continue
    for r in [g.exterior,*g.interiors]:
        c=[(round(x),round(y)) for x,y in r.coords][:-1]
        assert all(abs(x-a)+abs(y-b)<.01 for (x,y),(a,b) in zip(r.coords,c)),'not whole px'
        out.append(c)
s=s.replace(m[0],m[1]+' '.join(D(c,1) for c in out)+m[3])
new=['<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="%s"/>'%D(P('1090,1029 1090,1036 1088,1039 1084,1039 1078,1036 1076,1032'))]
new+=['<path id="shore-%s" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="%s"/>'%(k,D(P(v))) for k,v in sh.items()]
s=s.replace('</g>\n','\n'.join(new)+'\n</g>\n',1) if '</g>\n' in s else s.replace('</g>','\n'.join(new)+'\n</g>',1)
open(F,'w').write(s)
