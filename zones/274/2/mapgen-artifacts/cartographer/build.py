import re
from shapely.geometry import Polygon,LineString,box,Point,MultiLineString
from shapely.ops import unary_union,linemerge
from shapely import affinity
W=9;D=6
def octa(x,y):
    a,b=27,9
    return Polygon([(x-b,y-a),(x+b,y-a),(x+a,y-b),(x+a,y+b),(x+b,y+a),(x-b,y+a),(x-a,y+b),(x-a,y-b)])
def pier(x,y,side):  # wall mass, 16 yalm wide, 5.6 deep, in the middle of a wall; built for the west side
    p=Polygon([(x,y-13),(x+9,y-6),(x+9,y+6),(x,y+13)])
    return affinity.rotate(p,{'w':0,'n':90,'e':180,'s':270}[side],origin=(x,y))
def notch(x,y,side,d=13,o=43,i=25): # long side steps in
    p=Polygon([(x,y-o),(x+d,y-i),(x+d,y+i),(x,y+o)])
    return affinity.rotate(p,{'w':0,'n':90,'e':180,'s':270}[side],origin=(x,y))
def snapi(g):
    from shapely import set_precision; return set_precision(g,1)
def square(x,y):
    g=box(x-51,y-51,x+51,y+51)
    for s,dx,dy in(('w',-51,0),('e',51,0),('n',0,-51),('s',0,51)): g=g.difference(snapi(pier(x+dx,y+dy,s)))
    return snapi(g)
def hall(x,y,vert,sides,divide=False):
    hx,hy=(51,83) if vert else (83,51)
    g=box(x-hx,y-hy,x+hx,y+hy)
    for s in('n','s') if vert else('w','e'):
        dx,dy={'w':(-hx,0),'e':(hx,0),'n':(0,-hy),'s':(0,hy)}[s]; g=g.difference(snapi(pier(x+dx,y+dy,s)))
    for s in sides:
        dx,dy={'w':(-hx,0),'e':(hx,0),'n':(0,-hy),'s':(0,hy)}[s]; g=g.difference(snapi(notch(x+dx,y+dy,s)))
    if divide:
        b=box(x-60,y-5,x+60,y+5) if vert else box(x-5,y-60,x+5,y+60)
        g=g.difference(b.difference(box(x-D,y-6,x+D,y+6) if vert else box(x-6,y-D,x+6,y+D)))
    return snapi(g)
def diamond(x,y,tip):
    pts=[]
    q=[(0,-90),(36,-54),(27,-45),(45,-27),(54,-36),(81,-9)]
    arm={'n':[(0,-90)],'e':[(90,0)],'s':[(0,90)],'w':[(-90,0)]}
    flat={'n':[(-9,-81),(9,-81)],'e':[(81,-9),(81,9)],'s':[(9,81),(-9,81)],'w':[(-81,9),(-81,-9)]}
    mid=[(36,-54),(27,-45),(45,-27),(54,-36)]
    r=lambda p,k:p if k==0 else r((-p[1],p[0]),k-1)
    for k,s in enumerate('nesw'):
        pts+= (arm if s==tip else flat)[s]+[r(p,k) for p in mid]
    return Polygon([(x+a,y+b) for a,b in pts])
cor=lambda *p: LineString(p).buffer(W,cap_style='flat',join_style='mitre')
def ring(x,y): 
    o=[octa(x+a,y+b) for a in(0,128) for b in(0,128)]
    c=[cor((x,y),(x+128,y)),cor((x,y+128),(x+128,y+128)),cor((x,y),(x,y+128)),cor((x+128,y),(x+128,y+128))]
    return unary_union(o+c)
A={} # id: (name, main shape)
H={}
for i,n,x,y in(('northwest-hall','Northwest Hall',572,572),('northeast-hall','Northeast Hall',1532,572),('southwest-hall','Southwest Hall',572,1532),('southeast-hall','Southeast Hall',1532,1532)): H[i]=(n,square(x,y))
H['north-hall']=('North Hall',hall(1052,572,False,'ns'))
H['south-hall']=('South Hall',hall(1052,1532,False,'ns'))
H['west-hall']=('West Hall',hall(572,1052,True,'e'))
e=hall(1532,1052,True,'w')
e=e.difference(Polygon([(1583,1020),(1577,1033),(1577,1071),(1583,1084)])).union(Polygon([(1577,1043),(1587,1043),(1592,1052),(1587,1061),(1577,1061)]))
H['east-hall']=('East Hall',snapi(e))
H['inner-northwest-hall']=('Inner Northwest Hall',hall(828,796,True,'we',True))
H['inner-northeast-hall']=('Inner Northeast Hall',hall(1308,828,False,'ns',True))
H['inner-southwest-hall']=('Inner Southwest Hall',hall(796,1276,False,'ns',True))
H['inner-southeast-hall']=('Inner Southeast Hall',hall(1276,1308,True,'we',True))
R={ # area: name, base, corridors (all start/end at hall walls or inside the base)
'chambers-north-west':('Chambers North by West',ring(732,476),[((732,604),(732,668),(796,668),(796,713)),((860,476),(924,476),(924,540),(969,540))]),
'chambers-north-east':('Chambers North by East',ring(1244,540),[((1135,604),(1180,604),(1180,540),(1244,540)),((1372,540),(1481,540)),((1244,668),(1244,777))]),
'chambers-west-north':('Chambers West by North',ring(540,732),[((540,623),(540,732)),((540,860),(540,924),(604,924),(604,969)),((668,860),(777,860))]),
'chambers-east-north':('Chambers East by North',ring(1500,732),[((1391,796),(1436,796),(1436,732),(1500,732)),((1628,860),(1628,924),(1564,924),(1564,969))]),
'chambers-west-south':('Chambers West by South',ring(476,1244),[((476,1244),(476,1180),(540,1180),(540,1135)),((713,1308),(668,1308),(668,1372),(604,1372))]),
'chambers-east-south':('Chambers East by South',ring(1436,1244),[((1500,1135),(1500,1180),(1564,1180),(1564,1244)),((1564,1372),(1564,1481)),((1436,1244),(1327,1244))]),
'chambers-south-west':('Chambers South by West',ring(732,1436),[((969,1500),(924,1500),(924,1564),(860,1564)),((732,1564),(623,1564)),((860,1436),(860,1327))]),
'chambers-south-east':('Chambers South by East',ring(1244,1500),[((1308,1391),(1308,1436),(1372,1436),(1372,1500)),((1244,1628),(1180,1628),(1180,1564),(1135,1564))]),
'west-chamber':('West Chamber',octa(412,1052),[((412,1052),(521,1052))]),
'north-diamond-hall':('North Diamond Hall',diamond(1052,796,'n'),[((879,732),(924,732),(924,796),(1000,796)),((1100,796),(1180,796),(1180,860),(1225,860)),((1052,850),(1052,980))]),
'east-diamond-hall':('East Diamond Hall',diamond(1308,1052,'e'),[((1372,879),(1372,924),(1308,924),(1308,1000)),((1308,1100),(1308,1180),(1244,1180),(1244,1225)),((1124,1052),(1250,1052))]),
'south-diamond-hall':('South Diamond Hall',diamond(1052,1308,'s'),[((1225,1372),(1180,1372),(1180,1308),(1100,1308)),((1000,1308),(924,1308),(924,1244),(879,1244)),((1052,1124),(1052,1250))]),
'west-diamond-hall':('West Diamond Hall',diamond(796,1052,'w'),[((732,1225),(732,1180),(796,1180),(796,1100)),((796,1000),(796,924),(860,924),(860,879)),((850,1052),(980,1052))]),
}
# doors at the mouth of a chamber: jambs
jamb=[((1564,1217),(0,-1)),((1628,887),(0,1)),((1217,540),(-1,0)),((1409,1244),(-1,0)),((860,1409),(0,-1)),((439,1052),(1,0))]
plat=Polygon([(1046,980),(1036,991),(1052,1008),(1068,991),(1058,980)])
plats=[snapi(affinity.rotate(plat,90*k,origin=(1052,1052))) for k in range(4)]
pit=box(980,980,1124,1124).difference(unary_union(plats))
P={k:(n,snapi(unary_union([b]+[cor(*c) for c in cs]))) for k,(n,b,cs) in R.items()}
halls=unary_union([g for _,g in H.values()]+[box(980,980,1124,1124)])
# openings: where a corridor's flat end lies on a hall wall
opens=[]
for k,(n,b,cs) in R.items():
    for c in cs:
        for p in(c[0],c[-1]):
            if halls.boundary.distance(Point(p))<.5: opens.append(p)
print(len(opens),'openings')
N=5
def neck(g,x,y,dx,dy):
    for t in(-1,1):
        a=(x+t*D*abs(dy),y+t*D*abs(dx)); b=(x+t*(W+1)*abs(dy)+N*dx,y+t*(W+1)*abs(dx)+N*dy)
        g=g.difference(box(min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])))
    return g
shaft=box(980,980,1124,1124)
for k,(nm,g) in P.items():
    for x,y in opens:
        if g.boundary.distance(Point(x,y))>.5 or shaft.distance(Point(x,y))<.5: continue
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            if g.contains(Point(x+2*dx,y+2*dy)) and not g.contains(Point(x-2*dx,y-2*dy)): g=neck(g,x,y,dx,dy); break
        else: raise SystemExit(('neck',x,y))
    for (x,y),(dx,dy) in jamb:
        if g.contains(Point(x,y)): g=neck(g,x,y,dx,dy)
    P[k]=(nm,snapi(g))
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    tr.append((m[1],LineString(pts)))
used=set();cnt=0
def wid(l):
    global cnt
    b=l.buffer(5);c=[(t.intersection(b).length,i) for i,t in tr if i not in used]
    v,i=max(c)
    if v>8 and v>=.5*dict(tr)[i].length: used.add(i);return i
    cnt+=1;return f'wall-{cnt}'
def fmt(cs,z): return 'M'+' L'.join(f'{round(a)},{round(b)}' for a,b in cs)+(' Z' if z else '')
def path(g):
    s=''
    for p in(g.geoms if g.geom_type=='MultiPolygon' else[g]):
        for r in[p.exterior,*p.interiors]: s+=' '+fmt(list(r.simplify(0.1).coords)[:-1],True)
    return s.strip()
def lines(g):
    if g.geom_type=='LineString': g=MultiLineString([g])
    g=linemerge([x for x in g.geoms if x.length>.5]); 
    return [g] if g.geom_type=='LineString' else list(g.geoms)
def tidy(l):  # drop collinear points, also over a ring's start
    c=list(l.simplify(.1).coords)
    if c[0]==c[-1]:
        c=c[:-1]
        c=[p for i,p in enumerate(c) if abs((p[0]-c[i-1][0])*(c[(i+1)%len(c)][1]-p[1])-(p[1]-c[i-1][1])*(c[(i+1)%len(c)][0]-p[0]))>.1]
        return c,True
    return c,False
out=[];n=0
def group(i,name,floor,walls,extra=''):
    global n
    n+=1; o=[f'<g id="{i}" data-name="{name}">',f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{path(floor)}"/>']
    for l in walls:
        c,z=tidy(l)
        o.append(f'<path id="{wid(l)}" class="rm-s-wall_built" data-layer="walls" d="{fmt(c,z)}"/>')
    out.append('\n'.join(o+([extra] if extra else [])+['</g>']))
gap=unary_union([Point(p).buffer(D,cap_style='square') for p in opens])
for i,(nm,g) in H.items(): group(i,nm,g,lines(g.boundary.difference(gap)))
for i,(nm,g) in P.items():
    b=g.boundary
    for p in opens:  # the end of a corridor is the hall's wall
        if g.boundary.distance(Point(p))<.5:
            x,y=p; h=LineString([(x-W,y),(x+W,y)]); v=LineString([(x,y-W),(x,y+W)])
            b=b.difference(h if g.boundary.intersection(h).length>11 and halls.boundary.intersection(h).length>11 else v)
    L=lines(b)
    group(i,nm,g,L)
from shapely.geometry import MultiPolygon
group('lift-shaft','Lift Shaft',MultiPolygon(plats),[],f'<path id="wall-900" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="{path(pit)}"/>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(len(used),'traced ids',cnt,'own')
