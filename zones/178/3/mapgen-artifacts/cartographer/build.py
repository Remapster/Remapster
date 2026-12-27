import math
# points are (x,y); ('H',cx,cy) = arc r56 round that hall, counterclockwise on screen, to the next point
h1,h2,h3,h4,h5=[('H',)+c for c in ((768,640),(768,896),(1024,896),(1280,896),(1280,640))]
A=[(1232,867),h4,(1240,936),(1231,945),(1073,945),(1064,936),h3,(1004,843),(995,824),(980,817),(812,817),(797,824),(788,843),h2,
 (728,856),(719,847),(719,689),(728,680),h1,(715,660),(696,669),(689,684),(689,852),(696,867),(715,876),h2,(797,944)]
B=[(816,925),h2,(808,856),(817,847),(975,847),(984,856),h3,(1044,949),(1053,968),(1068,975),(1236,975),(1251,968),(1260,949),h4,
 (1333,876),(1352,867),(1359,852),(1359,684),(1352,669),(1333,660),h5,(1320,680),(1329,689),(1329,847),(1320,856),h4,(1251,848)]
R=56
def d(pts,my=False,first='M'):
    out=[];i=0;arc=None;prev=None
    Y=lambda y:2048-y if my else y
    for p in pts:
        if p[0]=='H': arc=p;continue
        if prev is None: out.append(f'{first}{p[0]},{Y(p[1])}')
        elif arc:
            cx,cy=arc[1:]; T=2*math.pi
            a=math.atan2(prev[1]-cy,prev[0]-cx);b=math.atan2(p[1]-cy,p[0]-cx); span=(a-b)%T
            mids=sorted(((a-math.atan2(v,u))%T,(cx+u,cy+v)) for u,v in ((56,0),(0,56),(-56,0),(0,-56)))
            for q in [m for t,m in mids if .15<t<span-.15]+[p]:
                out.append(f'A{R},{R} 0 0 {int(my)} {q[0]},{Y(q[1])}')
            arc=None
        else: out.append(f'L{p[0]},{Y(p[1])}')
        prev=p
    return ' '.join(out)
def rot(p): return (2048-p[0],1792-p[1])   # hall 2's channel -> hall 4's
rim0,rim1=(793,939),(811,921)
side=[(816,925),(823,932),(823,942),(832,951),(853,953),(853,966),(838,981),(825,981),(823,960),(814,951),(804,951),(797,944)]
def rimarc(p,sw,my): return f'A14,14 0 0 {sw^int(my)} {p[0]},{2048-p[1] if my else p[1]}'
def chan(my,r):
    f=rot if r else (lambda p:p)
    return d([f(rim1)]+[f(p) for p in side]+[f(rim0)],my)+' '+rimarc(f(rim1),1,my)+' Z'
def floor(my):
    s=d(A,my)+' '+d([rim0],my,'L')+' '+rimarc(rim1,1,my)+' '+d(B,my,'L')
    return s+' '+d([rot(rim0)],my,'L')+' '+rimarc(rot(rim1),1,my)+' Z'
def warp(mx,my):
    X=lambda x:2048-x if mx else x
    Y=lambda y:2048-y if my else y
    s=1^int(mx)^int(my); P=lambda x,y:f'{X(x)},{Y(y)}'
    disc=f'M{P(774,625)} A16,16 0 1 {s} {P(783,634)} Z'
    wall=f'M{P(763,636)} L{P(774,625)} A16,16 0 1 {s} {P(783,634)} L{P(772,645)}'
    return disc,wall
def grp(name,title,my,ids):
    o=[f'<g id="{name}" data-name="{title}">',
     f'<path id="floor-{name}" class="rm-f-floor_built" data-layer="floor-L0" d="{floor(my)}"/>']
    for mx,s in ((0,'west'),(1,'east')):
        a,w=warp(mx,my)
        o.append(f'<path id="floor-warp-{name}-{s}" class="rm-f-floor_built" data-layer="floor-L1" d="{a}"/>')
        o.append(f'<path id="ledge-warp-{name}-{s}" class="rm-s-wall_built" data-layer="walls" d="{w}"/>')
    for i,p in zip(ids,(d(A,my),d(B,my),chan(my,0),chan(my,1))):
        o.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{p}"/>')
    return '\n'.join(o+['</g>'])
base=open('drawing.svg').read().split('</defs>',1)[0]+'</defs>\n'
open('out/drawing.svg','w').write(base+grp('north-halls','North halls',0,('wall-t8fe44','wall-tf21cb','ledge-tb6adb','ledge-channel-ne'))+'\n'+
 grp('south-halls','South halls',1,('wall-t1fa39','wall-south-inner','ledge-tea994','ledge-tccf19'))+'\n</svg>\n')
s=open('out/drawing.svg').read()
n=1
for g in ('north-halls','south-halls'):
    s=s.replace(f'id="floor-{g}"',f'id="floor-{n}"')
    for k,w in enumerate(('west','east'),1):
        s=s.replace(f'floor-warp-{g}-{w}"',f'floor-{n+k}"').replace(f'ledge-warp-{g}-{w}"',f'ledge-{n+k}"')
    n+=3
s=s.replace('ledge-channel-ne','ledge-7').replace('wall-south-inner','wall-1')
open('out/drawing.svg','w').write(s)
