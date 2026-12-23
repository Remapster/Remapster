import re, math, json
F='out/decor.svg'; s=open(F).read()
els={}
def add(a,x): els.setdefault(a,[]).append(x)
def P(id,layer,cls,pts,close=False,area=None):
    d='M'+' L'.join(f'{round(x,1):g},{round(y,1):g}' for x,y in pts)+(' Z' if close else '')
    add(area,f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>')
water=[(898,476),(898,524),(914,524),(914,708),(918,736),(925,757),(943,777),(963,792),(988,794),(1004,794),(1027,791),(1048,776),(1066,757),(1072,736),(1076,708),(1076,524),(1092,524),(1092,476)]
rot=lambda p:[(1990-x,2048-y) for x,y in p]
sh=lambda p:[(x+205,y) for x,y in p]
idt=lambda p:p
docks={'dock-sandoria':idt,'dock-kazham':sh,'dock-bastok':rot,'dock-windurst':lambda p:sh(rot(p))}
for a,f in docks.items():
    k=a[5:]
    P('water.'+k,'water','rm-f-water_city',f(water),True,a)
    P(f'wall-top.{k}.a','landmarks','rm-s-building',f([(911,524),(898,524),(898,809),(963,809)]),area=a)
    P(f'wall-top.{k}.b','landmarks','rm-s-building',f([(1080,524),(1093,524),(1093,809),(1027,809)]),area=a)
    P(f'gangway.{k}','landmarks','rm-s-building',f([(926,643),(938,643),(938,656),(926,656)]),True,a)
fl=lambda p:[(x,2048-y) for x,y in p]
for room,c,wl,south in [(470,970,945,0),(495,1021,995,0),(473,1175,1150,0),(498,1226,1200,0),(496,970,945,1),(471,1021,995,1),(497,1175,1150,1),(472,1226,1200,1)]:
    wr=wl+50; g=fl if south else idt
    for side,w,k in (('w',wl+2,-1),('e',wr-2,1)):
        P(f'counter.{room}.{side}1','decorations','rm-s-decoration',g([(w,848.5),(c+k*10,848.5),(c+k*6.5,852),(c+k*6.5,858),(c+k*10,861.5),(w,861.5)]),area=f'room-{room}')
        P(f'counter.{room}.{side}2','decorations','rm-s-decoration',g([(w,880),(c+k*17,880),(c+k*7,888),(c+k*7,900)]),area=f'room-{room}')
add('tower','<rect id="tower.ornament" data-layer="landmarks" class="rm-s-building" x="727" y="1016" width="16" height="16"/>')
gate=[(1357,986),(1451,986),(1451,1001),(1443,1001),(1443,1014),(1392,1014)]
P('gate.north','landmarks','rm-s-building',gate,area='harbor-bridge-east')
P('gate.south','landmarks','rm-s-building',fl(gate),area='harbor-bridge-east')
def arc(id,p,q,R,area='tower'):
    add(area,f'<path id="{id}" data-layer="landmarks" class="rm-s-building" d="M{p[0]:.1f},{p[1]:.1f} A{R},{R} 0 0 1 {q[0]:.1f},{q[1]:.1f}"/>')
G=(296,364); S=(680,190); I=(680,153)
def yat(c,x,sg): return (x,1024+sg*math.sqrt(c[1]**2-(x-c[0])**2))
def meet(c):  # with great ring, dy>0
    d=c[0]-G[0]; x=G[0]+(G[1]**2-c[1]**2+d*d)/(2*d); return x,math.sqrt(G[1]**2-(x-G[0])**2)
arc('ring.great-north',yat(G,432,-1),(659,1006),364)
arc('ring.great-south',(659,1042),yat(G,478,1),364)
arc('ring.lower-jeuno',(777,1187),yat((296,510),448,1),510)
pts=json.load(open('scratch/cross.json')) if 0 else None
def edge(poly,c,sg):
    out=[]
    for (x0,y0),(x1,y1) in zip(poly,poly[1:]):
        f=lambda t:math.hypot(x0+t*(x1-x0)-c[0],y0+t*(y1-y0)-1024)-c[1]
        if f(0)*f(1)<0:
            a,b=0,1
            for _ in range(40):
                m=(a+b)/2
                if f(a)*f(m)<=0:b=m
                else:a=m
            y=y0+a*(y1-y0)
            if (y-1024)*sg>0: out.append((x0+a*(x1-x0),y))
    return out[0]
QW=[(634,749),(652,774),(678,812),(690,836),(707,878),(714,900)]
QE=[(669,761),(686,788),(701,815),(713,842),(724,870),(733,898),(739,927)]
LW=[(724,1097),(720,1122),(714,1148),(707,1170),(690,1212),(678,1236)]
LE=[(743,1097),(739,1121),(733,1150),(724,1178),(713,1206),(701,1233)]
for n,c,endN,endS in (('outer',S,(866,986),yat(S,863.5,1)),('inner',I,(829,986),(825.3,1072))):
    x,dy=meet(c)
    arc(f'ring.{n}-north-w',(x,1024-dy),edge(QW,c,-1),c[1])
    arc(f'ring.{n}-north-e',edge(QE,c,-1),endN,c[1])
    if n=='outer': endS=yat(S,864,1)
    arc(f'ring.{n}-south-e',endS,edge(LE,c,1),c[1])
    arc(f'ring.{n}-south-w',edge(LW,c,1),(x,1024+dy),c[1])
for a,l in els.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)(.*?)(</g>)'%a,lambda m:m[1]+'\n'.join(l)+'\n'+m[3],s,flags=re.S); assert n==1,a
open(F,'w').write(s)

L=json.load(open('out/labels.json')); keep={l['id']:l for l in L['labels'] if l['type']=='exit'}
def up(i,anchor,arrow,**lab):
    l=keep[i]
    if anchor:l['anchor']={'map':anchor}
    l['arrow'].update(arrow); l['label'].update(lab)
up('exit.zone_line:z6u0',None,dict(gap=143,length=70),offset=[236,0])
up('exit.zone_line:z6u4',None,dict(angle=270,gap=32,length=70),offset=[-41,-156],valign='middle')
up('exit.zone_line:z6u2',[661,1281],dict(angle=127,gap=14,length=56),offset=[-212,107],valign='middle')
up('exit.residential:zmrs',None,dict(gap=14,length=84),offset=[-122,0])
out=list(keep.values())
def lb(id,t,anchor,text,note,off=(0,0),leader=None,room=None,**k):
    d=dict(id=id,type=t,anchor={'map':list(anchor)},label=dict(text=text,offset=list(off),align=k.pop('align','center'),valign='middle',**k),note=note)
    if leader:d['leader']=leader
    if room:d['room']=room
    out.append(d)
lb('bridge.harbor','place',(1412,938),'Harbor Bridge','gamemap: printed at (1412, 942); 4 px up, clear of the grid line y 960')
for i,t,x,y,n in (('sandoria',"San d'Oria",992,578,''),('kazham','Kazham',1194,600,'; 3 px west, clear of the grid line x 1216 (F016)'),('bastok','Bastok',992,1432,''),('windurst','Windurst',1194,1456,'')):
    lb('dock.'+i,'building',(x,y),t,f'gamemap: printed at ({x}, {y})'+n,rotate=-90)
for i,y in (('north',896),('south',1152)):
    lb('ata.'+i,'door',(1097.5,y),'Air Travel Agency',f'gamemap: printed at (1097, {868 if i=="north" else 1178}); wrapped and two sizes smaller, between the two agencies, so that no letter lies on a room wall (F004)',wrap=100)
lb('shop.duty-free','building',(1010,1037),'Duty-Free Shop','gamemap: printed at (884, 1625); the leader keeps west of the agency block and east of the ring',(-126,588),dict(points=[[-60,0],[-144,84]],shape='straight',attach='top',start='dot'),469)
lb('shop.chocobo','building',(1230,1026),'Chocobo Stables','gamemap: printed at (1627, 1192)',(216,166),dict(points=[[166,166]],shape='straight',attach='left',start='dot'),468,align='left')
json.dump({'units':'px','labels':out},open('out/labels.json','w'),indent=1,ensure_ascii=False)
