# r1: python r1.py SCALE_NORTH SCALE_REST  -> rewrites out/decor.svg
import sys,re
from math import cos,sin,radians,hypot
S=dict(default=float(sys.argv[2])); S['north-wing']=float(sys.argv[1])
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<(circle|path|use) id="(ring|column|drop|machine)[^>]*/>\n','',s)
# machine: ring r 6.5 open towards the arm (angle a), legs away from the arm and 60 deg either side of it
def machine(area,id,x,y,a):
    P=lambda r,d:'%d %d'%(round(x+r*cos(radians(a+d))),round(y+r*sin(radians(a+d))))
    Q=lambda r,d:'%.1f %.1f'%(x+r*cos(radians(a+d)),y+r*sin(radians(a+d)))
    d=f'M{Q(7,45)} A7 7 0 1 1 {Q(7,-45)}'
    for l in (60,180,300): d+=f' M{Q(7,l)} L{Q(12,l)}'
    return area,f'<path id="{id}" data-layer="landmarks" class="rm-s-building" d="{d}"/>'
W={'north-wing':(1024,576,'h'),'west-wing':(512,960,'v'),'east-wing':(1536,960,'v'),'south-west-wing':(768,1536,'h'),'south-east-wing':(1280,1536,'h')}
out=[];n=1
for w,(cx,cy,o) in W.items():
    b=w[:-5]
    if o=='h': out+=[machine(w,f'machine.{b}.west',cx-134,cy,0),machine(w,f'machine.{b}.east',cx+134,cy,180)]; D=[(cx,cy-77,-90),(cx,cy+77,90)]
    else: out+=[machine(w,f'machine.{b}.north',cx,cy-134,90),machine(w,f'machine.{b}.south',cx,cy+134,-90)]; D=[(cx-77,cy,180),(cx+77,cy,0)]
    k=S.get(w,S['default'])
    for x,y,a in D:
        out.append((w,f'<use id="drop-{n}" data-layer="decorations" href="#rm-one-way" x="{x-58*k:g}" y="{y-21*k:g}" width="{112*k:g}" height="{40*k:g}" transform="rotate({a} {x} {y})"/>')); n+=1
out.append(machine('middle-building','machine.middle',1024,1088,90))
for a,e in out: s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m.group(1)+e+'\n',s)
open(p,'w').write(s)
