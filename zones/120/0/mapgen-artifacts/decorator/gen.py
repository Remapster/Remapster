import re,math,json,subprocess
from shapely.geometry import LineString
from shapely.ops import unary_union
D=open('drawing.svg').read()
def pts(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,D).group(1)
    return [tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',d)]
def path(p,close=True): return 'M'+' L'.join('%g,%g'%(round(x),round(y)) for x,y in p)+(' Z' if close else '')
sea=[(0,0),(2048,0),(2048,610)]+pts('wall-109')[::-1]+[(1378,676),(1335,700),(1290,706),(1258,700),(1243,676)]+pts('wall-108')[::-1]+pts('wall-7')+pts('wall-8')+pts('wall-110')+pts('wall-11')+pts('wall-12')+pts('wall-111')+[(1328,1650),(1320,1800),(1310,2048),(0,2048)]
q=[]
for p in sea:
    if not q or q[-1]!=p:q.append(p)
out={}
def add(a,s): out.setdefault(a,[]).append(s)
add('coast','<path id="water.sea" data-layer="water" class="rm-f-water" d="%s"/>'%path(q))
R=[[(750,751),(765,753),(790,750),(808,750),(822,752),(850,750),(872,753),(885,750),(900,752),(909,759),(913,772),(920,781),(938,785),(955,783),(985,782),(1000,787),(1007,797),(1011,808),(1020,815),(1033,819),(1040,830),(1041,848),(1039,862),(1041,882),(1042,905),(1041,928),(1036,939),(1026,944),(1008,943),(992,945),(973,946)],
[(1041,882),(1058,880),(1078,879),(1100,879),(1125,879),(1134,872),(1137,860),(1138,840),(1137,828),(1141,820),(1152,816),(1175,815),(1198,816),(1218,815),(1229,821),(1233,834),(1238,844),(1250,848),(1265,847),(1290,849),(1310,847),(1322,853),(1328,866),(1334,876),(1345,880),(1370,879),(1384,883),(1391,892),(1393,908),(1391,930),(1391,955),(1393,980),(1393,1015),(1391,1030),(1381,1038),(1367,1042),(1360,1051),(1359,1075),(1360,1105),(1361,1130),(1360,1150),(1366,1163),(1380,1169),(1389,1176),(1391,1195),(1393,1215),(1391,1238),(1394,1254),(1404,1262),(1417,1266),(1424,1277),(1425,1295),(1424,1312),(1426,1331)]]
g=unary_union([LineString(r).buffer(3.5,cap_style=1,quad_segs=3) for r in R]).simplify(.4)
d=' '.join(path(list(c.coords)[:-1]) for c in [g.exterior,*g.interiors])
add('field','<path id="road" data-layer="decorations" class="rm-f-road" fill-rule="evenodd" d="%s"/>'%d)
def ridge(i,c):
    L=[];Rr=[]
    for k,(x,y,w) in enumerate(c):
        a=c[max(k-1,0)];b=c[min(k+1,len(c)-1)]
        tx,ty=b[0]-a[0],b[1]-a[1];n=math.hypot(tx,ty);nx,ny=-ty/n,tx/n
        L.append((x+nx*w,y+ny*w)); 
        if w: Rr.append((x-nx*w,y-ny*w))
    p=L+Rr[::-1];n=len(p);s='M%d,%d'%(round(p[0][0]),round(p[0][1]))
    for k in range(n):
        a,b,e,f=p[k-1],p[k],p[(k+1)%n],p[(k+2)%n]
        sharp0=k==0 and c[0][2]==0; 
        c1=b if sharp0 else (b[0]+(e[0]-a[0])/6,b[1]+(e[1]-a[1])/6)
        c2=(e[0]-(f[0]-b[0])/6,e[1]-(f[1]-b[1])/6)
        s+=' C%.0f,%.0f %.0f,%.0f %.0f,%.0f'%(*c1,*c2,*e)
    add('field','<path id="%s" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="%s Z"/>'%(i,s))
ridge('ridge-north',[(855,835,0),(865,847,5),(876,857,2),(889,868,5),(900,878,2),(914,890,8),(925,903,2),(932,914,5),(940,925,0)])
ridge('ridge-north-end',[(963,955,0),(969,965,4),(976,976,0)])
ridge('ridge-south-tip',[(1101,1132,0),(1104,1140,2),(1107,1148,0)])
ridge('ridge-south',[(1109,1153,0),(1113,1165,5),(1117,1177,2),(1124,1199,7),(1137,1220,7),(1144,1236,2),(1151,1260,7),(1154,1275,4),(1154,1286,5)])
for k,(x,y) in enumerate([(1267,724),(1292,716),(1362,716),(1260,755),(1356,813),(1388,851)]):
    add('field','<circle id="crater-%d" data-layer="landmarks" class="rm-s-decoration" cx="%d" cy="%d" r="8"/>'%(k+1,x,y))
for i in range(20,26):
    p=pts('wall-%d'%i);X=sum(a for a,_ in p)/len(p);Y=sum(b for _,b in p)/len(p)
    add('towers','<path id="tower-%d" data-layer="landmarks" class="rm-f-ink_deco" d="%s"/>'%(i-19,path([(X+(a-X)*.74,Y+(b-Y)*.74) for a,b in p])))
H={'gausebit-mountains':[(1031,1036),(1056,1040),(1055,1083),(1090,972),(1125,970),(1160,968),(1194,940),(1226,938),(1252,953),(1213,962),(1252,975),(1276,979),(1284,1006),(1282,1056),(1064,1106),(1098,1104),(1134,1108),(1170,1134),(1206,1136),(1190,1106),(1223,1118),(1250,1099)],
'rock-g6':[(832,716),(864,718),(848,726)],'rock-l7':[(1502,907)],
'field':[(792,878),(849,914),(901,952),(802,984),(1568,906),(928,1338)]}
k=0
for a,L in H.items():
    for x,y in L:
        s=[1,1.08,.94,1.05,.92][k%5];w,h=36*s,34*s
        t=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if k%3==1 else ''
        k+=1
        add(a,'<use id="hill-%d" data-layer="decorations" href="#rm-hill" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(k,x-18*s,y-32*s,w,h,t))
S=open('decor.svg').read()
for a,L in out.items():
    S,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(L)+'\n',S);assert n==1,a
open('out/decor.svg','w').write(S)
B=json.load(open('labels.json')) if 0 else json.load(open('exits.json'))
J=json.load(open('out/labels.json'));E={l['id'].split(':')[-1]:l for l in J['labels'] if l['type']=='exit'}
def ex(i,at,ang,gap,ln,off,al,va,wrap=320,why=''):
    l=E[i];l['anchor']={'map':list(at)};l['arrow']={'angle':ang,'gap':gap,'length':ln}
    l['label'].update(offset=off,align=al,valign=va,wrap=wrap);l['note']='exits: the zone name from exits.json. '+why
ex('z3c4',(448,704),180,8,84,[-96,-36],'center','middle',320,'Arrow from the end of the bridge; name above it, as the game map prints it, clear of the grid line')
ex('z3c2',(424,973),151,8,84,[-134,82],'center','middle',400,'Arrow from the end of the bridge along it; name under its head')
ex('z3c0',(1437,1512),90,8,80,[36,112],'center','top',250,'Arrow from the end of the way, name below it as on the game map')
ex('z3c6',(973,1400),90,4,40,[30,-10],'left','middle',170,'Short arrow and name beside it, so that both stay on the land')
ex('z3c8',(1267,1370),90,4,44,[14,53],'left','middle',170,'Short arrow and name beside it, so that both stay on the land')
L=list(E.values())
for w in json.load(open('water-names.json'))['labels']:
    w['note']='zone: water-names.json, given position';L.append(w)
def nm(i,t,txt,at,note): L.append({'id':i,'type':t,'anchor':{'map':at},'label':{'text':txt,'offset':[0,0],'align':'center','valign':'middle'},'note':note})
nm('bridge.harbor','place','Harbor Bridge',[372,740],'gamemap: printed at (372, 740)')
nm('bridge.great-jeuno','place','Great Jeuno Bridge',[320,908],'gamemap: printed at (388, 940), there across the bridge; moved beside it')
nm('mountains.gausebit','relief_name','Gausebit\nMountains',[1168,1024],'gamemap: printed at (1170, 1020)')
json.dump({'units':'px','labels':L},open('out/labels.json','w'),indent=1)
