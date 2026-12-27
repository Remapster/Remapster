import math,re,json
G={}
def add(a,s): G.setdefault(a,[]).append(s)
n={}
def ln(a,p,q,name):
    n[name]=n.get(name,0)+1
    f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    add(a,f'<path id="stair-{name}-{n[name]}" class="rm-s-stair" data-layer="stairs" d="M{f(p[0])},{f(p[1])} L{f(q[0])},{f(q[1])}"/>')
def V(a,name,xs,y0,y1):
    for x in xs: ln(a,(x,y0),(x,y1),name)
def H(a,name,ys,x0,x1):
    for y in ys: ln(a,(x0,y),(x1,y),name)
def hit(c,d,poly):
    best=None
    for (x1,y1),(x2,y2) in zip(poly,poly[1:]):
        ex,ey=x2-x1,y2-y1; D=d[0]*ey-d[1]*ex
        if abs(D)<1e-9: continue
        t=((x1-c[0])*ey-(y1-c[1])*ex)/D; u=((x1-c[0])*d[1]-(y1-c[1])*d[0])/D
        if t>0 and -1e-6<=u<=1+1e-6 and (best is None or t<best): best=t
    return best
def fan(a,name,c,a0,a1,poly,k=7,r=4):
    for i in range(k):
        an=math.radians(a0+(a1-a0)*i/(k-1)); d=(math.cos(an),math.sin(an)); t=hit(c,d,poly)
        assert t,(name,i)
        ln(a,(c[0]+d[0]*r,c[1]+d[1]*r) if 0<i<k-1 else c,(c[0]+d[0]*t,c[1]+d[1]*t),name)
R=lambda a,b,s=5: list(range(a,b+1,s))
H('north','exit',R(663,688),1139,1165)
V('north','north',R(1042,1075),755,781)
fan('north','north',(1037,781),270,180,[(1037,755),(1024,755),(1015,760),(1011,768),(1011,781)])
H('north','north',R(786,819),1011,1037)
V('north-east','east-a',R(1303,1326),755,781)
V('north-east','east-b',R(1358,1391),755,781)
fan('north-east','east-b',(1395,781),270,360,[(1395,755),(1408,755),(1417,760),(1421,768),(1421,781)])
H('north-east','east-b',R(786,819),1395,1421)
H('north-east','east-c',R(846,879),1395,1421)
fan('north-east','east-c',(1395,883),0,90,[(1421,883),(1421,896),(1417,903),(1408,909),(1395,909)])
V('long-hall','hall-cave',R(1230,1263),883,909)
fan('long-hall','hall-cave',(1267,883),90,0,[(1267,909),(1281,909),(1289,904),(1293,896),(1293,883)])
H('long-hall','hall-cave',[878],1267,1293)
H('altar','altar-n',[904,909,914],627,653); H('altar','altar-s',[938,943,948],627,653)
H('altar','altar-w',[855,860],614,627); H('altar','altar-e',[855,860],653,666)
V('altar','cave',[622],753,781)
fan('altar','cave',(627,781),270,360,[(627,753),(639,753),(647,757),(653,768),(653,781)])
H('altar','cave',R(786,819),627,653)
V('altar','apse-n',[597,602,607],1005,1012); V('altar','apse-s',[597,602,607],1036,1043)
V('south-west','sw-a',R(723,746),1139,1165)
H('south-west','sw-b',R(1229,1262),627,653)
fan('south-west','sw-b',(627,1267),0,90,[(653,1267),(653,1280),(649,1288),(641,1293),(627,1293)])
V('south-west','sw-b',[622],1267,1293)
def along(p,k):
    L=[0]
    for a,b in zip(p,p[1:]): L.append(L[-1]+math.dist(a,b))
    o=[]
    for i in range(k):
        s=L[-1]*i/(k-1)
        for j in range(len(p)-1):
            if s<=L[j+1]+1e-9:
                f=(s-L[j])/(L[j+1]-L[j]); o.append((p[j][0]+f*(p[j+1][0]-p[j][0]),p[j][1]+f*(p[j+1][1]-p[j][1]))); break
    return o
out=[(1169,1251),(1172,1240),(1180,1232),(1192,1222),(1206,1214)]; inn=[(1186,1257),(1193,1247),(1202,1239),(1213,1231)]
for nm,mx,my in (('nw',0,0),('ne',1,0),('sw',0,1),('se',1,1)):
    m=lambda p:((2464-p[0]) if mx else p[0],(2560-p[1]) if my else p[1])
    for p,q in zip(along(out,10),along(inn,10)): ln('gallery',m(p),m(q),'gal-'+nm)
# pond
add('garden','<path id="pond-garden" class="rm-f-pond" data-layer="water" d="M917,979 L883,979 L863,984 L849,998 L841,1010 L840,1024 L841,1038 L849,1052 L863,1064 L883,1069 L917,1069 L915,1066 L916,1049 L884,1051 L871,1046 L861,1036 L858,1023 L858,1014 L872,999 L886,996 L895,1000 L915,998 L915,982 Z"/>')
add('garden','<path id="pond-garden-edge" class="rm-s-water_edge" data-layer="water" d="M917,979 L915,982 L915,998 L895,1000 L886,996 L872,999 L858,1014 L858,1023 L861,1036 L871,1046 L884,1051 L916,1049 L915,1066 L917,1069"/>')
def box(a,i,x,y,w,h,c='rm-s-decoration',l='decorations'): add(a,f'<path id="{i}" class="rm-f-paper {c}" data-layer="{l}" d="M{x},{y} L{x+w},{y} L{x+w},{y+h} L{x},{y+h} Z"/>')
def disc(a,i,x,y,r): add(a,f'<circle id="{i}" class="rm-f-paper rm-s-decoration" data-layer="decorations" cx="{x}" cy="{y}" r="{r}"/>')
k=0
for y in (1273,1287):
    for x in (880,902,923): k+=1; box('kitchen',f'table-kitchen-{k}',x,y,13,8)
for k,(x,y) in enumerate([(1203,1184),(1244,1184),(1203,1374),(1240,1374)],1): box('hall',f'table-hall-{k}',x,y,13,8)
for k,y in enumerate([1206,1231,1329,1354],1): disc('hall',f'pillar-hall-{k}',1232,y,4)
disc('altar','pillar-altar-1',624,953,4); disc('altar','pillar-altar-2',656,953,4)
0 and box('altar','altar-stone',634,865,12,8,'rm-s-building','landmarks')
def arrow(a,i,x,y,rot):
    t=f' transform="rotate({rot} {x} {y})"' if rot else ''
    add(a,f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{x-44}" y="{y-21}" width="112" height="40"{t}/>')
arrow('north-east','one-way-north',1257,768,180)
arrow('south-west','one-way-south-west',791,1152,0)
arrow('altar','one-way-altar',640,845,90)
s=open('decor.svg').read()
for g,v in G.items():
    s,c=re.subn(r'(<g id="%s" [^>]*>\n)'%g,lambda m:m[1]+'\n'.join(v)+'\n',s); assert c==1,g
open('out/decor.svg','w').write(s)
d=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.load(open('out/labels.json'))
for l in d['labels']:
    if l['id'].endswith('z4f4'):
        l['label'].update(text='Yhoator\nJungle',offset=[186,-61],align='center',valign='middle'); l['note']='gamemap: printed at (1337, 628)'
L={'z4f4':(270,48,84,None),'z4fi':(329,64,84,(752,640,'left')),'z4fe':(35,63,84,(746,1394,'left')),'z4fc':(45,70,60,(1494,1056,'center'))}
for l in d['labels']:
    a,g,n_,p=L[l['id'][-4:]]; l['arrow']=dict(angle=a,gap=g,length=n_)
    if p:
        x,y=l['anchor']['map']; l['label'].update(offset=[round(p[0]-x,2),round(p[1]-y,2)],align=p[2],valign='middle'); l['note']+='; moved so that its arrow starts at the end of the drawn way'
json.dump(d,open('out/labels.json','w'),indent=2)
