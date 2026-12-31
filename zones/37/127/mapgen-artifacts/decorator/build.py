import subprocess,math
def add(area,els):
    subprocess.run(['./mgpy','svgq.py','add',area,'\n'.join(els)],check=True)
L='data-layer="landmarks" class="rm-f-paper rm-s-building"'
h=[]
n=0
for y in (796,892,956,1052,1116,1212):
    for x in (960,1088):
        n+=1; h.append(f'<circle id="pillar-{n}" {L} cx="{x}" cy="{y}" r="6"/>')
n=0
for y in (764,924,1084,1244):
    for x in (912,1120):
        n+=1; h.append(f'<rect id="wall-pillar-{n}" {L} x="{x}" y="{y-6}" width="16" height="12"/>')
for x,w,s in ((944,686,1),(1104,686,1),(890,956,1),(1158,956,1),(890,1052,-1),(1158,1052,-1),(968,1322,-1),(1080,1322,-1)):
    n+=1; y=w+4*s
    h.append(f'<path id="wall-pillar-{n}" {L} d="M{x-6},{w} L{x-6},{y} A6,6 0 0 {0 if s>0 else 1} {x+6},{y} L{x+6},{w} Z"/>')
D='data-layer="decorations" class="rm-s-detail"'
h.append(f'<path id="dais-west" {D} d="M969,686 L969,710 L979,716 L979,768 L990,780 L1000,780 L1000,750"/>')
h.append(f'<path id="dais-east" {D} d="M1079,686 L1079,710 L1069,716 L1069,768 L1058,780 L1048,780 L1048,750"/>')
for i,y in enumerate((750,755,760,765),1):
    h.append(f'<path id="dais-step-{i}" data-layer="stairs" class="rm-s-stair" d="M1000,{y} L1048,{y}"/>')
add('great-hall',h)
r=['<circle id="ring-inner" data-layer="landmarks" class="rm-s-building" cx="1024" cy="491" r="24"/>']
base=[(-4,-54),(-4,-44),(-7,-37),(-7,-31),(7,-31),(7,-37),(4,-44),(4,-54)]
for name,a in (('north',0),('south-east',120),('south-west',240)):
    t=math.radians(a); c,s=math.cos(t),math.sin(t)
    p=[(round(1024+x*c-y*s),round(491+x*s+y*c)) for x,y in base]
    f=lambda q:f'{q[0]},{q[1]}'
    r.append(f'<path id="ring-arm-{name}" {L} d="M{f(p[0])} L{f(p[1])} L{f(p[2])} L{f(p[3])} A31,31 0 0 1 {f(p[4])} L{f(p[5])} L{f(p[6])} L{f(p[7])} Z"/>')
add('north-chamber',r)
