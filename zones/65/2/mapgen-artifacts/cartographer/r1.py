import re
f='out/drawing.svg'; t=open(f).read()
def wall(a,b):   # the same corner on the floor's edge and the wall line
    global t
    t,n=re.subn(rf'(?<!\d){a[0]},{a[1]}(?!\d)',f'{b[0]},{b[1]}',t); print(a,b,n)
def stub(i,d):
    global t
    t,n=re.subn(rf'(id="wall-{i}" [^>]*? d=")[^"]*"',rf'\g<1>{d}"',t); assert n==1
wall((1178,704),(1177,704)); wall((1189,704),(1191,704))
wall((1152,870),(1152,872))
wall((1024,858),(1024,857)); wall((1024,870),(1024,872))
wall((1049,1024),(1048,1024)); wall((1062,1024),(1064,1024))
stub(8,'M1177,704 L1179,704'); stub(9,'M1191,704 L1188,704')
stub(11,'M1152,872 L1152,869')
stub(12,'M1024,857 L1024,860'); stub(13,'M1024,872 L1024,869')
stub(14,'M1048,1024 L1051,1024'); stub(15,'M1064,1024 L1061,1024')
t=t.replace('</g>\n</svg>','<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="M1152,730 L1118,730 L1118,742 L1152,742 Z"/>\n</g>\n</svg>')
open(f,'w').write(t)
