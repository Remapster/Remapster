import re,sys
R=55
# a run is a list of (x,y,kind): L line, A arc r55 to here, B the same, the long way, H along a basin's head (no wall drawn: the basin's line is there)
L=lambda *p:[(x,y,'L') for x,y in p]
A=lambda x,y:[(x,y,'A')]
H=lambda *p:[(x,y,'H') for x,y in p]
def mir(run,fx=None,fy=None): return [((fx-x if fx else x),(fy-y if fy else y),k) for x,y,k in run]
def d(run,sw,close=False,head=True):
    out=[];prev=None
    for i,(x,y,k) in enumerate(run):
        if i==0: out.append(f'M{x},{y}')
        elif k=='L' or (k=='H' and head): out.append(f'L{x},{y}')
        elif k=='H': out.append(f'M{x},{y}')
        else: out.append(f'A{R} {R} 0 {int(k=="B")} {sw} {x},{y}')
    s=' '.join(out)
    s=re.sub(r'(M\S+ )+(?=M)','',s); s=re.sub(r' M\S+$','',s)
    return s+(' Z' if close else '')
groups={}
def add(g,name,xml): groups.setdefault((g,name),[]).append(xml)
def floor(g,p,layer='floor-L0',n=1): add(*g,f'<path id="floor-{g[0]}-{n}" class="rm-f-floor_built" data-layer="{layer}" d="{p}"/>')
def wall(g,i,p,layer='walls',extra=''): add(*g,f'<path id="{i}" class="rm-s-wall_built" data-layer="{layer}"{extra} d="{p}"/>')
U=' data-unreached="1"'
poly=lambda pts,close=False:'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
# the basin at a chamber's south-west, from the chamber's centre
BAS=[(-42,26),(-34,23),(-26,26),(-23,34),(-26,42),(-32,49),(-37,55),(-46,56),(-53,65),(-47,71),(-57,85),(-69,85),(-85,69),(-85,57),(-71,47),(-65,53),(-56,46),(-55,37),(-49,32)]
def basin(g,i,cx,cy,sx=1,sy=1): wall(g,i,poly([(cx+sx*a,cy+sy*b) for a,b in BAS],True))
# --- north-west way (north-east is its mirror)
E_=L((340,448),(340,464),(344,487),(366,493),(384,498),(472,498),(492,525))+A(563,596)+L((590,616),(590,715))+[(562,715,'B')]+L((562,628),(550,616))+A(483,622)
HD=H((486,618),(489,610),(486,602),(478,599),(470,602),(466,605))
W_=A(472,538)+L((460,526),(384,526),(370,531),(342,536),(324,530),(302,506),(296,483),(301,462),(301,448))
def tele(g,i,pts,sw):
    (a,b,c,e)=pts; wall(g,i,f'M{a[0]},{a[1]} L{b[0]},{b[1]} A16 16 0 1 {sw} {c[0]},{c[1]} L{e[0]},{e[1]}')
for g,fx,sw,ids in ((('northwest-way','North-west way'),None,1,('wall-tc64dc','wall-t4ea7e','wall-t3945e')),(('northeast-way','North-east way'),2048,0,('wall-t70448','wall-t84eda','wall-t5c-ne'))):
    m=lambda r:mir(r,fx); X=lambda x:fx-x if fx else x
    floor(g,d(m(E_+HD+W_),sw,True))
    add(*g,f'<path id="floor-{g[0]}-past" class="rm-f-floor_built" data-layer="context" data-covered="no" d="{poly([(X(301),448),(X(301),412),(X(340),412),(X(340),448)],True)}"/>')
    wall(g,ids[0],d(m(E_),sw)); wall(g,ids[1],d(m([(466,605,'L')]+W_),sw))
    basin(g,ids[2] if not fx else 'wall-basin-ne',X(512),576,-1 if fx else 1)
    tele(g,'ledge-teleporter-'+g[0][:9],[(X(568),742),(X(568),757),(X(584),757),(X(584),742)],1-sw)
# --- south-west way with the entrance hall (south-east is its mirror)
S1=L((562,1077))+[(590,1077,'B')]+L((590,1176),(563,1196))+A(474,1256)+L((462,1268),(462,1343),(456,1343),(456,1386),(470,1401),(582,1401))
S2=L((582,1320),(590,1303),(604,1291),(622,1286),(658,1286),(676,1291),(690,1303),(698,1320),(698,1480),(694,1493),(686,1507),(674,1519),(658,1530),(647,1530),(647,1590))
S3=L((633,1590),(633,1530),(622,1530),(606,1519),(594,1507),(586,1493),(582,1480),(582,1416),(463,1416),(441,1393),(441,1343),(434,1343),(434,1256),(461,1236))+A(466,1187)
SH=[(x,1792-y,'H') for x,y,_ in HD[::-1]][1:]+H((483,1170))
S4=A(550,1176)+L((562,1164),(562,1077))
GO=[(582,1318),(582,1480),(586,1493),(594,1507),(606,1519),(622,1530),(658,1530),(674,1519),(686,1507),(694,1493),(698,1480),(698,1318)]
GI=[(698,1318),(684,1318),(678,1328),(678,1477),(674,1490),(663,1502),(652,1509),(628,1509),(617,1502),(606,1490),(602,1477),(602,1328),(596,1318),(582,1318)]
for g,fx,sw,ids in ((('southwest-way','South-west way'),None,1,('wall-t493bd','wall-tecbc3','wall-tbasin-sw','wall-td1b38','ledge-t86aa8','ledge-tb3fba')),(('southeast-way','South-east way'),2048,0,('wall-t0caf9','wall-t070b3','wall-t3a98d','wall-tcece7','ledge-t0daaf','ledge-t1786f'))):
    m=lambda r:mir(r,fx); X=lambda x:fx-x if fx else x; q=lambda pts:[(X(x),y) for x,y in pts]
    floor(g,d(m(S1+S2+S3+SH+S4),sw,True))
    add(*g,f'<path id="floor-{g[0]}-past" class="rm-f-floor_built" data-layer="context" data-covered="no" d="{poly(q([(633,1590),(633,1622),(647,1622),(647,1590)]),True)}"/>')
    k=[(698,1401),(721,1401),(743,1423),(743,1440),(729,1440),(729,1429),(715,1415),(698,1415)]
    floor(g,poly(q(k),True),n='shut')
    wall(g,'wall-shut-a-'+g[0][:9],poly(q(k[:4])),extra=U); wall(g,'wall-shut-b-'+g[0][:9],poly(q(k[4:])),extra=U)
    wall(g,ids[0],d(m([(483,1170,'L')]+S4+S1[1:]+S2),sw)); wall(g,ids[1],d(m(S3),sw))
    basin(g,ids[2] if fx else 'wall-basin-sw',X(512),1216,-1 if fx else 1,-1)
    tele(g,'ledge-teleporter-'+g[0][:9],[(X(568),1050),(X(568),1035),(X(584),1035),(X(584),1050)],sw)
    # the ledge 10 yalms up (GO, GI) is left out: nobody reaches it and it would hide walked floor
    wall(g,ids[4],poly(q([(583,1489),(602,1479),(622,1473),(627,1461)]))); wall(g,ids[5],poly(q([(697,1489),(678,1479),(658,1473),(653,1461)])))
# --- the great chambers
rd=lambda cx,cy,s:[(cx+s*(x-512),cy+s*(y-576),'H') for x,y,_ in HD]
IN=L((888,758),(872,778),(850,786),(842,808),(822,824))+A(739,878)
OUT1=rd(768,832,1); OUT2=A(715,819)+A(715,717)+A(781,651)+A(883,651)+A(925,658)
RH=[(896+(512-x),704+(576-y),'H') for x,y,_ in HD[::-1]][::-1]
RH=RH if RH[-1][:2]==(942,675) else RH[::-1]
RH=RH[1:] if RH[0][:2]==(925,658) else RH
half=L((973,940),(946,920),(946,756),(934,744))+[(888,758,'A')]+IN[1:]+OUT1+OUT2+RH+A(947,724)+L((974,744),(974,908),(986,920))+A(1075,980)
g=('central-way','Central way'); h2=mir(half,2048,1920)
floor(g,d(half+h2[1:],1,True)); wall(g,'wall-tcefe4',d(half,1,head=False)); wall(g,'wall-t49d63',d(h2,1,head=False))
def tb(g,n,fx,fy,sw):
    f=lambda x,y:(fx-x if fx else x,fy-y if fy else y)
    tele(g,'ledge-teleporter-'+n,[f(762,710),f(752,700),f(764,688),f(774,698)],sw)
    s=-1 if fx else 1; t=-1 if fy else 1; 
    basin(g,'wall-basin-'+n+'-a',*f(768,832),s,t); basin(g,'wall-basin-'+n+'-b',*f(896,704),-s,-t)
tb(g,'cnw',None,None,1); tb(g,'cse',2048,1920,1)
lone=[(942,675,'L')]+[(888,758,'A')]+IN[1:]+OUT1+OUT2
for g,n,fx,fy,i in ((('northeast-chamber','North-east chamber'),'cne',2048,None,'wall-t1d6fd'),(('southwest-chamber','South-west chamber'),'csw',None,1920,'wall-td2452')):
    m=mir(lone,fx,fy)
    floor(g,d(mir(lone+RH,fx,fy),0,True)); wall(g,i,d(m,0,head=False)); tb(g,n,fx,fy,0)
src=open('drawing.svg').read(); top=src[:src.index('</defs>')+7]
open('out/drawing.svg','w').write(top+'\n'+'\n'.join(f'<g id="{a}" data-name="{b}">\n'+'\n'.join(v)+'\n</g>' for (a,b),v in groups.items())+'\n</svg>\n')
# ids: a kind and a number, unless traced
import math
def curves(m):
    x0,y0,r,big,sw,x1,y1=[float(v) for v in m.groups()]
    dx,dy=x1-x0,y1-y0; q=math.hypot(dx,dy); h=math.sqrt(max(0,r*r-q*q/4)); sg=1 if big!=sw else -1
    cx,cy=(x0+x1)/2-sg*h*dy/q,(y0+y1)/2+sg*h*dx/q
    a0=math.atan2(y0-cy,x0-cx); da=(math.atan2(y1-cy,x1-cx)-a0)%(2*math.pi)
    if not sw: da-=2*math.pi
    n=math.ceil(abs(da)/math.radians(80)); t=da/n; k=4/3*math.tan(t/4)*r; o=[]
    for i in range(n):
        u,v=a0+i*t,a0+(i+1)*t
        e=(x1,y1) if i==n-1 else (cx+r*math.cos(v),cy+r*math.sin(v)); f=(x0,y0) if i==0 else (cx+r*math.cos(u),cy+r*math.sin(u))
        c=(f[0]-k*math.sin(u),f[1]+k*math.cos(u),e[0]+k*math.sin(v),e[1]-k*math.cos(v),*e)
        o.append('C%d,%d %d,%d %d,%d'%tuple(round(z) for z in c))
    return m.group(0)[:m.group(0).index(' A')]+' '+' '.join(o)
p='out/drawing.svg'; s=open(p).read()
while ' A55' in s: s=re.sub(r'(?<=[MLC ])(-?\d+),(-?\d+) A(55) \d+ 0 ([01]) ([01]) (\d+),(\d+)',curves,s,count=1)
n={'floor':0,'wall':0,'ledge':0}
s=s.replace('ledge-t86aa8-under','ledge-t86aa8.1').replace('ledge-tb3fba-under','ledge-tb3fba.1').replace('ledge-t0daaf-under','ledge-t0daaf.1').replace('ledge-t1786f-under','ledge-t1786f.1').replace('"ledge-t1786f','"ledge-t05f8d')
def f(m):
    k,r=m.group(1),m.group(2)
    if re.fullmatch(r't[0-9a-f]{5}(\.\d+)?',r): return m.group(0)
    n[k]+=1; return f' id="{k}-{n[k]}"'
s=re.sub(r' id="(floor|wall|ledge)-([^"]+)"',f,s)
for fx in (0,2048):
    P=lambda c,*q:c+' '.join(f'{fx-x if fx else x},{y}' for x,y in q)
    for a,b,c,e,h1,h2 in (((590,1303),(604,1291),0,(622,1286),(582,1298),(598,1286)),((676,1291),(690,1303),0,(698,1320),(682,1286),(698,1298)),((694,1493),(686,1507),(674,1519),(658,1530),(698,1502),(680,1522)),((606,1519),(594,1507),(586,1493),(582,1480),(600,1522),(582,1502))):
        old=' '.join(P('L',z) for z in (a,b,c,e) if z); assert old in s,old
        s=s.replace(old,P('C',h1,h2,e))
open(p,'w').write(s)
