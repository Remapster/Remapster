import re, math, json
s=open('decor.svg').read()   # placed, empty version
d=open('drawing.svg').read()
def put(area,x):
    global s
    k=re.search(r'<g id="%s"[^>]*>\n'%area,s).end(); s=s[:k]+x+s[k:]
R=lambda v:str(int(round(v)))
def poly(p,close=True): return 'M'+' L'.join(R(x)+','+R(y) for x,y in p)+(' Z' if close else '')
def lm(id,dd,cls='rm-f-paper rm-s-building',extra=''):
    return f'<path id="{id}" data-layer="landmarks" class="{cls}" {extra}d="{dd}"/>\n'
coast=re.search(r'id="wall-58".*? d="M([^"]*)"',d).group(1)
c=[tuple(map(float,p.split(','))) for p in coast.replace('L','').split()]
north=[(1720,0),(1660,200),(1600,360),(1540,470),(1505,522),(1482,544)]
south=[(1456,1500),(1480,1580),(1540,1700),(1620,1840),(1700,2048)]
put('coast',f'<path id="water-sea" data-layer="water" class="rm-f-water" d="{poly([(2048,0)]+north+c+south+[(2048,2048)])}"/>\n'
 +'<path id="coast-north" data-layer="decorations" class="rm-s-decoration" d="M1505,522 L1494,530 L1482,544 L1465,565"/>\n')
# towers: centre, way the entrance faces (deg, clockwise from east)
T=[(752,912,90),(1104,912,90),(1008,1072,90),(1232,1040,0),(880,1200,0),(1072,1296,270)]
for i,(x,y,a) in enumerate(T,1):
    out=''
    for k,off in enumerate((60,120,180,240,300),1):
        t=math.radians(a+off); u=(math.cos(t),math.sin(t)); v=(-u[1],u[0])
        q=[(x+u[0]*r+v[0]*w,y+u[1]*r+v[1]*w) for r,w in((9,-3),(15,-2),(15,2),(9,3))]
        out+=lm(f'tower-{i}-foot-{k}',poly(q,False),extra='')
    put(f'tower-{i}',out)
# black structures, tall
for n,(x,y,a) in enumerate([(847,1013,30),(1101,1062,0),(1121,1208,0),(817,1295,0)],1):
    pts=[]
    for k in range(16):
        r=10 if k%2==0 else 7; t=math.radians(a+k*22.5); pts.append((x+r*math.cos(t),y+r*math.sin(t)))
    put('snowfields',lm(f'black-spire-{n}',poly(pts))+f'<circle id="black-spire-{n}-top" data-layer="landmarks" class="rm-f-ink" cx="{x}" cy="{y}" r="2.5"/>\n')
for n,(x,y) in enumerate([(976,912),(938,1027),(863,1143),(1297,1072),(1273,1192)],1):
    p=[(-7,-7),(0,-5),(7,-7),(5,0),(7,7),(0,5),(-7,7),(-5,0)]
    put('snowfields',lm(f'black-hold-{n}',poly([(x+a,y+b) for a,b in p])))
for nm,xs,y in(('north',(904,918),832),('south',(1097,1111),1344)):
    put('snowfields',''.join(lm(f'gate-{nm}-{k}',poly([(x-3,y-4),(x+4,y-4),(x+4,y+3),(x-3,y+3)])) for k,x in enumerate(xs,1)))
fort=[(1318,1256),(1321,1249),(1325,1246),(1331,1246),(1335,1249),(1338,1258),(1327,1260),(1320,1256)]
put('cliffs',lm('black-fort',poly(fort)))
open('out/decor.svg','w').write(s)
L=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.loads(__import__('subprocess').check_output(['git','show','HEAD:out/labels.json']))
for l in L['labels']:
    if l['link']['zone']==84:
        l['anchor']['map']=[1040,1586]; l['arrow'].update(gap=24,length=84)
        l['label'].update(offset=[0,146],wrap=420)
        l['note']='gamemap: printed at (1078, 1665); moved to the end of the tunnel the data shows'
    else:
        l['anchor']['map']=[704,784]; l['arrow'].update(angle=180.0,gap=24,length=84)
        l['label'].update(offset=[-136,0],align='right',valign='middle')
        l['note']='gamemap: printed at (438, 784); the way leaves the map westward'
w=json.load(open('water-names.json'))['labels'][0]
w['note']='gamemap: printed at (1650, 1006), as SEA OF SHUMEYO; spelling and place from water-names.json'
L['labels'].append(w)
json.dump(L,open('out/labels.json','w'),indent=2)
