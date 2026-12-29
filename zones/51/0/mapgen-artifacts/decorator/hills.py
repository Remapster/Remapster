import sys;sys.path.insert(0,'scratch')
import json,re,subprocess,random
from shapely.geometry import box,LineString,Point,Polygon
from shapely.ops import unary_union
from free import LN,T
random.seed(5)
tx=subprocess.run(['./mgpy','svgq.py','labels','--full'],capture_output=True,text=True).stdout
B=[box(*map(float,m)).buffer(8) for m in re.findall(r'box ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)',tx)]
B+=[LineString([tuple(map(float,q.split(','))) for q in m.split()]).buffer(6) for m in re.findall(r'^ +leader ([\d., ]+)$',tx,re.M)]
D=json.load(open('out/labels.json'))['labels']
import math
for l in D:
    ax,ay=l['anchor']['map']
    if 'leader' in l:
        # to nearest point of its box
        o=l['label']['offset']; h=[b for m,b in zip(D,B) if m is l]
        b=h[0]; att=l['leader'].get('attach'); q=b.bounds
        e={'bottom':(ax if l['type']=='exit' else (q[0]+q[2])/2,q[3]),'top':(ax,q[1]),'left':(q[0],(q[1]+q[3])/2),'right':(q[2],(q[1]+q[3])/2)}[att]
        B.append(LineString([(ax,ay),*[(ax+u,ay+v) for u,v in l['leader'].get('points',[])],e]).buffer(8))
    if 'arrow' in l:
        a=l['arrow'];t=math.radians(a['angle']);u=(math.cos(t),math.sin(t));B.append(LineString([(ax+u[0]*r,ay+u[1]*r) for r in(a['gap']-5,a['gap']+a['length']+5)]).buffer(12))
dec=open('out/decor.svg').read()
poly=lambda i:unary_union([Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',s)]).buffer(0) for s in re.search(r'id="%s"[^>]* d="([^"]*)"'%i,dec).group(1).split('M')[1:2]])
sea=[poly('water.sicklemoon'),poly('water.niuhe')]
isl=Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',re.search(r'id="wall-8"[^>]* d="([^"]*)"',open('drawing.svg').read()).group(1))]).buffer(0)
sea[1]=sea[1].difference(isl)
B+=[box(x-19,y-34,x+19,y+18) for x,y in((784,591),(432,1010),(1616,944),(1198,910),(1262,1010),(978,1394),(882,1425))]
B+=[box(690,1185,730,1210)]+[LineString([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m)]).buffer(8) for m in re.findall(r'id="leader[^>]* d="([^"]*)"',dec)]
for m in re.finditer(r'<path id="floor[^>]* d="([^"]*)"',open('drawing.svg').read()):
    g=Polygon()
    for s in m.group(1).split('M')[1:]:
        g=g.symmetric_difference(Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',s)]).buffer(0))
    B.append(g.buffer(3))
B+=[box(1386,1172,1430,1220),box(1360,1192,1408,1206)]
MT=[(975,1040,0,1.0),(1105,1038,1,.93),(1042,1046,1,1.07)]
B+=[box(x-50,y-65,x+50,y) for x,y,_,_ in MT]
OLD=json.load(open('scratch/hills_r0.json'))
C=' '.join(f'{x},{y}' for x,y in OLD)
gr='giwahb-watchtower,northern-way,bhaflau-way,al-zahbi-road,eastern-watchtower,northeast-woods,judenah,zfech-rise,ghuluf-watchtower,western-woods,central-woods,eastern-woods,southern-woods,mamook-woods,southwest-ridge,southeast-hollow,hazklah-islet'.split(',')
def area(x,y):
    if x>1110 and y>1530:return gr[16]
    if y>1480:return 'southeast-hollow' if x>920 else 'southern-woods' if x>780 else 'southwest-ridge' if y>1590 else 'mamook-woods'
    if x>1470 and y<840:return 'al-zahbi-road'
    if x>1490 and y<1000:return 'eastern-watchtower'
    if x>1300: return 'bhaflau-way' if y<830 else 'judenah'
    if x>1150: return 'northeast-woods' if y<1000 else 'eastern-woods'
    if y<850: return 'giwahb-watchtower' if x<830 else 'northern-way'
    if y<1035 and x>760: return 'zfech-rise'
    if x<480 and y<1100: return 'ghuluf-watchtower'
    if x<600: return 'western-woods'
    return 'central-woods' if x<1000 else 'eastern-woods'
out=[];done=[];lost=[]
for c in C.split():
    x0,y0=map(int,c.split(',')); best=None
    for dx in range(-32,33,2):
        for dy in range(-32,33,2):
            d=dx*dx+dy*dy
            if d>1050 or(best and d>=best[0]):continue
            x,y=x0+dx,y0+dy; b=box(x-18,y-32,x+18,y+2)
            if any(LN[i].intersects(b.buffer(3)) for i in T.query(b.buffer(3))) or any(b.intersects(q) for q in B) or any(b.intersects(s) for s in sea): continue
            if any(math.hypot(x-p,y-q)<26 for p,q in done):continue
            best=(d,x,y)
    if not best: lost.append(c);continue
    _,x,y=best;done.append((x,y))
for x,y in sorted(done,key=lambda p:p[1]):
    k=random.choice([1,1,.94,1.07]); m=random.random()<.4
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    out.append([area(x,y),f'<use href="#rm-hill" class="rm-stencil" data-layer="decorations" x="{x-18*k:.1f}" y="{y-32*k:.1f}" width="{36*k:.1f}" height="{34*k:.1f}"{t}/>'.replace(' class="rm-stencil"','')])
for x,y,m,k in MT:
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    out.append(['zfech-rise',f'<use href="#rm-mountain" data-layer="landmarks" x="{x-60*k:.1f}" y="{y-78*k:.1f}" width="{120*k:.1f}" height="{80*k:.1f}"{t}/>'])
json.dump(out,open('scratch/hills.json','w')); print(len(done),'lost',lost)
