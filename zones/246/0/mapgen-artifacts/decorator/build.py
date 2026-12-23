import json,re,sys,shutil
sys.path.insert(0,'scratch')
import numpy as np
def fit(p):
    p=np.array(p,float);A=np.c_[2*p,np.ones(len(p))];b=(p**2).sum(1)
    c=np.linalg.lstsq(A,b,rcond=None)[0];return c[0],c[1],(c[2]+c[0]**2+c[1]**2)**.5
SW=fit([(775,1185),(762,1240),(740,1290),(705,1340),(670,1380),(625,1420),(575,1455),(530,1477),(447,1505)])
print('SW',SW)
W=(312.5,1024,349);O=(679,1022,187);I=(679,1022,153)
def inter(a,b,south):
    dx,dy=b[0]-a[0],b[1]-a[1];d=np.hypot(dx,dy);x=(a[2]**2-b[2]**2+d*d)/(2*d);h=(a[2]**2-x*x)**.5
    ps=[(a[0]+x*dx/d-s*h*dy/d,a[1]+x*dy/d+s*h*dx/d) for s in(1,-1)]
    return tuple(round(v) for v in (max if south else min)(ps,key=lambda p:p[1]))
onW,onE=inter(W,O,False),inter(W,I,False); oS,iS=inter(W,O,True),inter(W,I,True)
print(onW,onE,oS,iS)
G={}
def add(g,s):G.setdefault(g,[]).append(s)
def path(g,i,layer,cls,d):add(g,f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"/>')
def arc(i,p,q,r):path('west-plaza',i,'landmarks','rm-s-building',f'M{p[0]},{p[1]} A{r},{r} 0 0 1 {q[0]},{q[1]}')
def at(c,x):return (x,round(c[1]+(c[2]**2-(x-c[0])**2)**.5))
arc('west.arc-north',(430,695),(659,1006),349)
arc('west.arc-south',(659,1042),(470,1335),349)
arc('ring.outer-north-w',onW,(690,836),187); arc('ring.outer-north-e',(712,838),(867,986),187)
arc('ring.inner-north-w',onE,(704,871),153); arc('ring.inner-north-e',(726,876),(829,986),153)
# broken where the arrow to Lower Jeuno passes
arc('ring.outer-south-e',(859,1072),at(O,728),187); arc('ring.outer-south-w',at(O,698),oS,187)
arc('ring.inner-south-e',(829,1060),at(I,734),153); arc('ring.inner-south-w',at(I,704),iS,153)
arc('south-west.arc',(775,1183),(447,1505),round(SW[2]))
add('west-plaza','<rect id="crossing.plinth" data-layer="landmarks" class="rm-s-building" x="727" y="1015" width="18" height="18"/>')
for g,x,y in(('dock-sandoria',926,641),('dock-kazham',1131,641),('dock-bastok',1052,1392),('dock-windurst',1257,1392)):
    add(g,f'<rect id="{g}.square" data-layer="landmarks" class="rm-s-building" x="{x}" y="{y}" width="12" height="12"/>')
# water: the pits, with the walkway cut out; runs out to where the game map ends it
N="M918,448 L1072,448 L1072,720 L1071,732 L1068,744 L1063,755 L1055,765 L1047,774 L1037,781 L1026,786 L1014,789 L1003,790 L1003,773 L979,773 L970,771 L962,767 L954,761 L947,755 L942,747 L938,739 L934,720 L934,669 L947,663 L947,636 L934,629 L934,594 L918,594 Z"
def tr(d,f):return re.sub(r'(\d+),(\d+)',lambda m:'%d,%d'%f(int(m[1]),int(m[2])),d)
for g,f in(('dock-sandoria',lambda x,y:(x,y)),('dock-kazham',lambda x,y:(x+205,y)),('dock-bastok',lambda x,y:(1990-x,2048-y)),('dock-windurst',lambda x,y:(2195-x,2048-y))):
    G[g].insert(0,f'<path id="{g}.water" data-layer="water" class="rm-f-water_city" d="{tr(N,f)}"/>')
# counters, on the middle of each counter top; door = middle of the way between them
for room,x0,c,s in((470,945,970,0),(495,995,1021,0),(473,1150,1174.5,0),(498,1200,1225.5,0),(496,945,970,1),(471,995,1021,1),(497,1150,1174.5,1),(472,1200,1225.5,1)):
    x1=x0+48;x0+=2;l=int(c-6.5);r=int(c+7);Y=(lambda y:2048-y) if s else (lambda y:y)
    P=lambda *p:'M'+' L'.join(f'{x},{Y(y)}' for x,y in p)
    k='rm-s-decoration'
    for n,p in(('hall-w',((x0,880),(l-8,880),(l,888),(l,900))),('hall-e',((x1,880),(r+8,880),(r,888),(r,900))),
      ('dock-w',((x0,848),(l-4,848),(l,852),(l,856),(l-4,860),(x0,860))),('dock-e',((x1,848),(r+4,848),(r,852),(r,856),(r+4,860),(x1,860)))):
        path(f'room-{room}',f'counter.{room}.{n}','decorations',k,P(*p))
for x in(1197,1212,1227): path('room-468',f'stall.{x}','decorations','rm-s-detail',f'M{x},1004 L{x},1018')
t=open('decor.svg').read()
for g,ss in G.items():
    t,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(ss)+'\n',t);assert n==1,g
open('out/decor.svg','w').write(t)
# labels
L=json.load(open('scratch/labels0.json'))['labels'];B={l['id']:l for l in L}
def ex(i,ang,gap,off,al,va,wrap,note):
    l=B[i];l['arrow'].update(angle=ang,gap=gap);l['label'].update(offset=off,align=al,valign=va,wrap=wrap);l['note']+='; '+note
def rel(i,x,y):a=B[i]['anchor']['map'];return [round(x-a[0],1),round(y-a[1],1)]
i='exit.zone_line:z6u0';ex(i,0,130,rel(i,1624,1024),'left','middle',320,'gamemap: printed at (1701, 1024); moved east, past the arrow')
i='exit.zone_line:z6u4';ex(i,272,34,rel(i,676,549),'center','middle',400,'gamemap: printed at (676, 549)')
i='exit.zone_line:z6u2';ex(i,101,66,rel(i,448,1394),'center','middle',400,'gamemap: printed at (448, 1388)')
i='exit.residential:zmrs';ex(i,180,92,rel(i,336,899),'center','middle',280,'gamemap: printed at (336, 899)')
def lab(i,t,a,p,typ='building',leader=None,al='center',rot=None,room=None,note=''):
    e={'id':i,'type':typ,'anchor':{'map':a},'label':{'text':t,'offset':[p[0]-a[0],p[1]-a[1]],'align':al,'valign':'middle'},'note':note}
    if rot is not None:e['label']['rotate']=rot
    if room:e['room']=room
    if leader:e['leader']=leader
    L.append(e)
lab('bridge.harbor','Harbor Bridge',[1411,986],[1411,935],'place',note='gamemap: printed at (1411, 942)')
lab('ata.north','Air\nTravel\nAgency',[1097.5,896],[1097.5,896],'region',note='gamemap: printed at (1110, 866); wrapped and one type smaller, between the two blocks it names, clear of their walls')
lab('ata.south','Air\nTravel\nAgency',[1097.5,1152],[1097.5,1152],'region',note='gamemap: printed at (1110, 1178); wrapped and one type smaller, between the two blocks it names, clear of their walls')
for n,t,x,y,Y in(('sandoria',"San d'Oria",994,600,576),('kazham','Kazham',1194,640,598),('bastok','Bastok',990,1433,1433),('windurst','Windurst',1194,1440,1456)):
    lab('dock.'+n,t,[x,y],[x,y],'place',rot=-90,note=f'gamemap: printed at ({x}, {Y})')
lab('shop.dutyfree','Duty-Free Shop',[1012,1040],[882,1634],leader={'points':[[-130,0]],'shape':'elbow','start':'dot','attach':'top'},room=469,note='gamemap: printed at (882, 1632)')
lab('stables.chocobo','Chocobo Stables',[1236,1030],[1446,1194],leader={'points':[[164,164]],'shape':'elbow','start':'dot','attach':'left'},al='left',room=468,note='gamemap: printed at (1626, 1194)')
json.dump({'units':'px','labels':L},open('out/labels.json','w'),indent=1,ensure_ascii=False)
