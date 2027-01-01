import json
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
rep(' data-pit="1"','')
def add(group,lines):
    global s
    a=s.index('<g id="%s"'%group); e=s.index('</g>',a)
    s=s[:e]+''.join('<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%l for l in lines)+s[e:]
add('east-tunnels',[('ledge-5','M1096,917 L1099,920 L1106,927 L1109,928')])
add('west-tunnels',[('ledge-6','M967,1003 L971,1000 L978,993 L981,992')])
add('south-canyon',[('wall-22','M689,1491 L678,1488 L676,1496 L678,1503 L683,1510 L687,1510'),
                    ('wall-23','M1456,1553 L1446,1552 L1444,1560 L1446,1567 L1451,1574 L1459,1568')])
open(p,'w').write(s)
