import re
p='out/drawing.svg';s=open(p).read()
def add(g,line):
    global s
    i=s.index(f'<g id="{g}"');j=s.index('</g>',i);s=s[:j]+line+'\n'+s[j:]
L=[('upper-tunnels',(883,769),(894,780)),('upper-tunnels',(1153,781),(1164,770)),('upper-tunnels',(1409,627),(1420,638)),
('upper-room-west',(385,1165),(396,1154)),('passage-west',(895,1267),(884,1278)),('passage-east',(1409,1267),(1420,1278))]
for n,(g,a,b) in enumerate(L,28):
    add(g,f'<path id="ledge-{n}" class="rm-s-wall_built" data-layer="walls" d="M{a[0]},{a[1]} L{b[0]},{b[1]}"/>')
def split(w,a,b,new,g):
    global s
    m=re.search(rf'<path id="{w}"[^>]*d="([^"]*)"/>',s);d=m[1];assert d.count(a+' L'+b)==1
    x,y=d.split(a+' L'+b)
    s=s.replace(m[0],m[0].replace(d,x+a));add(g,f'<path id="{new}" class="rm-s-wall_built" data-layer="walls" d="M{b}{y}"/>')
split('wall-79','576,1018','576,1030','wall-101','gate-room-west')
split('wall-92','1728,1030','1728,1018','wall-102','sewer-east')
add('gate-room-west','<path id="floor-28" class="rm-f-floor_built" data-layer="context" d="M576,1018 L544,1018 L544,1030 L576,1030 Z"/>')
add('sewer-east','<path id="floor-29" class="rm-f-floor_built" data-layer="context" d="M1728,1018 L1760,1018 L1760,1030 L1728,1030 Z"/>')
open(p,'w').write(s)
