import re,subprocess,sys,math
sys.path.insert(0,'.')
D=open('drawing.svg').read()
W={}
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"[^>]*>',D):
    W[m[1]]=[tuple(map(int,p)) for p in re.findall(r'(-?\d+),(-?\d+)',m[2])]
g=lambda n:W['wall-'+str(n)]
# the bay: coast from the north mouth round by the west, under the beaches, back to the north mouth
north=[(1098,722),(948,722)]; west=[(622,1140),(622,1214)]
bay=g(105)+west+g(106)+g(107)+g(108)+[(1201,1050),(1201,1190)]+g(109)+north
d=lambda p:'M'+' L'.join('%d,%d'%q for q in p)+' Z'
isl=' '.join(d(g(n)) for n in range(112,120))
body={k:[] for k in('north-beach','west-beach','east-beach','south-beach','glades','coast')}
wat=lambda i,p:'<path id="%s" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="%s"/>'%(i,p)
body['coast']+=[wat('water.bay',d(bay)+' '+isl),wat('water.southwest-bay',d(g(110))),wat('water.southeast-bay',d(g(111)))]
body['north-beach']+=['<path id="stair-pier-%d" class="rm-s-stair" data-layer="stairs" d="M985,%d L1001,%d"/>'%(k,y,y) for k,y in((1,943),(2,947))]
SZ={'palm':(48,52,24,50),'mountain':(120,80,60,78),'hill':(36,34,18,32)}
def use(i,s,x,y,k=1,mir=False,lay='decorations'):
    w,h,ax,ay=(v*k for v in SZ[s]); X,Y=x-ax,y-ay
    t=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if mir else ''
    return '<use id="%s" href="#rm-%s" data-layer="%s" x="%.1f" y="%.1f" width="%.1f" height="%.1f"%s/>'%(i,s,lay,X,Y,w,h,t)
M=[('mountain.main','mountain',1014,1110,1.1,0),('mountain.east','mountain',1103,1116,.92,1),('hill.west','hill',944,1098,1.05,0),('mountain.south','mountain',976,1231,.9,0)]
for i,s,x,y,k,m in M: body['glades'].append(use(i,s,x,y,k,m,'landmarks'))
# palms: base points read off the game map, moved to the nearest place clear of the lines
P=[(942,966),(926,988),(787,1026),(812,1036),(836,1050),(845,1094),(836,1130),(862,1150),
 (835,1244),(838,1284),(826,1296),(870,1318),(884,1346),
 (1190,996),(1212,1002),(1177,1032),(1155,1160),(1205,1212),
 (1232,1244),(1225,1288),(1254,1270),(1262,1296),(1135,1330),(1164,1326),(1182,1356)]
segs=[(a,b) for n,p in W.items() if n.startswith('wall') for a,b in zip(p,p[1:])]
pts=[(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n) for a,b in segs for n in[max(1,int(math.dist(a,b)//2))] for t in range(n+1)]
def bad(x,y,k):
    # crown ellipse, then trunk
    return sum(1 for px,py in pts if ((px-x)/(23*k))**2+((py-(y-34*k))/(17*k))**2<1 or (abs(px-x)<9 and y-24*k<py<y+4))
from itertools import product
def inpoly(q,p):
    c=False
    for (a,b),(e,f) in zip(p,p[1:]+p[:1]):
        if (b>q[1])!=(f>q[1]) and q[0]<(e-a)*(q[1]-b)/(f-b)+a: c=not c
    return c
wet=[bay,g(110),g(111)]+[v for n,v in W.items() if n.startswith('floor')]
done=[]
for n,(x,y) in enumerate(P):
    k=[1,.93,.9,.96,.91][n%5]; best=None
    for dx,dy in product(range(-48,49,2),repeat=2):
        q=(x+dx,y+dy); r=math.hypot(dx,dy)
        if r>48 or any((abs(q[0]-o[0])<30 and abs(q[1]-o[1])<48) for o in done) or any(inpoly(q,w) for w in wet): continue
        c=r+4*bad(*q,k)
        if best is None or c<best[0]: best=(c,q,bad(*q,k))
    if not best or best[2]>4: print('skip',(x,y),best); continue
    print((x,y),best); q=best[1]; done.append(q)
    a='north-beach' if q[1]<1000 else 'coast'
    body[a].append(use('palm.%d'%(n+1),'palm',*q,k,n%2))
S=open('decor.svg').read()
for a,v in body.items(): S=re.sub(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m[1]+'\n'.join(v)+'\n' if v else m[1],S)
open('out/decor.svg','w').write(S)
