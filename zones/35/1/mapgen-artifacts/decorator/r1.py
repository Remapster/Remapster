import math,re
P='out/decor.svg'
s=open(P).read()
s=re.sub(r'<(path|use) id="[^"]*(machine|drop-)[^"]*"[^>]*/>\n','',s)
add={}
def pt(cx,cy,r,a): return f"{cx+r*math.cos(math.radians(a)):.1f} {cy+r*math.sin(math.radians(a)):.1f}"
def legs(cx,cy,arm,r0,r1): return ' '.join(f"M{pt(cx,cy,r0,arm+d)} L{pt(cx,cy,r1,arm+d)}" for d in (60,180,300))
def machine(area,i,cx,cy,arm):
    r=6
    add.setdefault(area,[]).append(f'<path id="{i}" data-layer="landmarks" class="rm-s-building" d="M{pt(cx,cy,r,arm+38)} A{r} {r} 0 1 1 {pt(cx,cy,r,arm-38)}"/>')
    add[area].append(f'<path id="{i}-legs" data-layer="landmarks" class="rm-s-decoration" d="{legs(cx,cy,arm,8.5,10.8)}"/>')
machine('west-tower','west-tower-machine',512,1094,-90)
machine('north-tower','north-tower-machine',890,576,0)
machine('east-tower','east-tower-machine',1536,826,90)
machine('southwest-tower','southwest-tower-machine',902,1536,180)
machine('southeast-tower','southeast-tower-machine',1414,1536,180)
add['middle-halls']=[f'<path id="central-machine-legs" data-layer="landmarks" class="rm-s-decoration" d="{legs(1024,1088,90,9,12.5)}"/>']
k=.45
for a,i,x,y,rot in (('west-halls','drop-1',896,950,-90),('east-halls','drop-2',1152,950,-90),('west-halls','drop-3',896,1290,90),('east-halls','drop-4',1152,1290,90)):
    add.setdefault(a,[]).append(f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x+15.5-104*k:.1f}" y="{y-21.5*k:.1f}" width="{112*k:.1f}" height="{40*k:.1f}" transform="rotate({rot} {x} {y})"/>')
for a,l in add.items():
    s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s,count=1)
open(P,'w').write(s)
