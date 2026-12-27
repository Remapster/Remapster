import re
# group, id, outer corner, notch, outward normal
L=[('north-east-hall','ladder-platform-1',(1074,812),(1069,807),(1,-1)),
('north-east-hall','ladder-platform-2',(1172,818),(1177,813),(1,1)),
('west-hall','ladder-platform-3',(812,974),(807,979),(-1,-1)),
('east-hall','ladder-platform-4',(1236,946),(1241,941),(1,1)),
('east-hall','ladder-platform-5',(1230,1044),(1235,1049),(-1,1))]
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="ladder-platform-.*?/>\n','',s)
f=lambda v:f'{v:g}'
for g,i,c,n,o in L:
    t=((c[0]-n[0])/5,(c[1]-n[1])/5); P=(n[0]+4*t[0],n[1]+4*t[1])
    q=lambda a,b:f(P[0]+a*t[0]+b*o[0])+','+f(P[1]+a*t[1]+b*o[1])
    d=f'M{q(-1.5,1)} L{q(-1.5,7)} M{q(1.5,1)} L{q(1.5,7)} M{q(-1.5,3)} L{q(1.5,3)} M{q(-1.5,5.5)} L{q(1.5,5.5)}'
    e=f'<path id="{i}" class="rm-s-decoration" data-layer="decorations" d="{d}"/>\n'
    s,k=re.subn(rf'(<g id="{g}"[^>]*>\n.*?)(</g>)',lambda m:m[1]+e+m[2],s,count=1,flags=re.S); assert k==1
open(p,'w').write(s)
