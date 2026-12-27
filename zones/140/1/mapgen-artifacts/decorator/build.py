import re,json,subprocess
d=open('drawing.svg').read()
def P(i):
    s=re.search(r'<path id="%s"[^>]* d="([^"]+)"'%re.escape(i),d).group(1)
    return [tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',s)]
R=lambda i:P(i)[::-1]
wb=P('wall-7')
w46=R('wall-t46bd2')
pts=P('wall-t0ec44.2')+wb+P('wall-t25d6b')+P('wall-8')+P('wall-tbd8e8')+P('wall-t46bd2')+P('wall-10')\
 +P('wall-11')+P('wall-12')+R('wall-13')+R('wall-tbd8e8.3')+R('wall-t9b662.2')+R('wall-14')+R('wall-ta12aa')+R('wall-tb2f29')+R('wall-t0ec44.3')
out=[]
for p in pts:
    if not out or out[-1]!=p: out.append(p)
river='M'+' L'.join('%d,%d'%p for p in out)+' Z'
def add(a,s): subprocess.run(['./mgpy','svgq.py','add',a,s],check=True)
add('river','<path id="water.river" data-layer="water" class="rm-f-water" d="%s"/>'%river)
n='M804,670 L812,670 L818,675 L818,685 L812,690 L803,688 L800,682 L800,673 Z'
s='M740,1294 L749,1295 L754,1301 L752,1309 L745,1312 L736,1309 L734,1298 Z'
for a,k,p in(('north-camp','north',n),('south-bowl','south',s)):
    add(a,f'<path id="pond.{k}" data-layer="water" class="rm-f-pond rm-s-water_edge" d="{p}"/>')
for a,k,p in(('south-camp','rock.south-camp','M842,1196 L851,1194 L858,1200 L861,1210 L858,1218 L845,1219 L840,1209 Z'),
 ('south-camp','rock.south-camp-small','M902,1270 L908,1267 L913,1272 L912,1279 L906,1282 L901,1277 Z'),
 ('east-camp','rock.east-camp','M1262,1206 L1270,1204 L1276,1209 L1275,1218 L1267,1221 L1259,1215 Z')):
    add(a,f'<path id="{k}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{p}"/>')
for a,k,x,y in(('south-camp','post.south-hut',813,1223),('plateau','post.plateau-hut',1068,1012)):
    add(a,f'<path id="{k}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M{x-2},{y-4} L{x+2},{y-4} L{x+4},{y-2} L{x+4},{y+2} L{x+2},{y+4} L{x-2},{y+4} L{x-4},{y+2} L{x-4},{y-2} Z"/>')
def st(a,k,n,x,y,f=1):
    w,h,ax,ay=(32,28,16,26) if n=='hut' else (44,52,22,50)
    add(a,f'<use id="{k}" data-layer="decorations" href="#rm-{n}" x="{x-ax*f:g}" y="{y-ay*f:g}" width="{w*f:g}" height="{h*f:g}"/>')
for i,(a,x,y,f) in enumerate([('north-camp',836,692,1),('north-camp',848,722,.95),('west-camp',769,900,.95),('west-camp',802,890,1) ,('west-camp',836,890,.95),
 ('plateau',1044,920,1),('plateau',1078,924,.95),('plateau',1092,980,1),('low-ground',1282,844,.95),('east-camp',1287,1246,.95),('south-camp',884,1298,.95)],1): st(a,f'tent.{i}','hut',x,y,f)
for i,(x,y,f) in enumerate([(1072,1240,.95),(1112,1250,.9),(1082,1290,1),(1062,1328,.9),(1088,1350,.9),(1064,1374,.9)],1): st('south-woods',f'tree.{i}','tree',x,y,f)
