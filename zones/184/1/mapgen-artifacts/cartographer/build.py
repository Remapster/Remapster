import math,re
R=54
class P:
    """a line: points, and arcs to a point round a centre"""
    def __init__(s,x,y): s.pts=[(x,y)]; s.seg=[]
    def L(s,*p):
        for q in p: s.pts.append(q); s.seg.append(None)
        return s
    def A(s,q,c,cw,r=R): s.pts.append(q); s.seg.append((c,cw,r)); return s
    def rev(s):
        n=P(*s.pts[-1])
        for q,g in zip(s.pts[-2::-1],s.seg[::-1]):
            n.pts.append(q); n.seg.append(None if g is None else (g[0],1-g[1],g[2]))
        return n
    def add(s,o):
        if s.pts[-1]!=o.pts[0]: s.L(o.pts[0])
        s.pts+=o.pts[1:]; s.seg+=o.seg; return s
    def d(s,close=False,move=True):
        out=['M%d,%d'%s.pts[0]] if move else []
        for a,b,g in zip(s.pts,s.pts[1:],s.seg):
            if g is None: out.append('L%d,%d'%b); continue
            c,cw,r=g
            if c is None: big=0
            else:
                t=[math.atan2(p[1]-c[1],p[0]-c[0]) for p in (a,b)]
                for p in (a,b):
                    e=math.hypot(p[0]-c[0],p[1]-c[1])-r
                    if abs(e)>1.2: print('off circle',p,c,r,round(e,1))
                big=int(((t[1]-t[0]) if cw else (t[0]-t[1]))%(2*math.pi)>math.pi)
            out.append('A%d,%d 0 %d %d %d,%d'%(r,r,big,cw,*b))
        return ' '.join(out)+(' Z' if close else '')
# circles
NW1,NW2,NW3,NW4,SPN=(832,704),(864,768),(832,832),(768,864),(704,832)
mx=lambda p:(2048-p[0],p[1])
my=lambda p:(p[0],2048-p[1])
ro=lambda p:(2176-p[0],2048-p[1])
SW1,SW2,SW3,SW4,SPS=map(my,(NW1,NW2,NW3,NW4,SPN))
NE1,NE2,NE3=map(mx,(NW1,NW2,NW3)); NE4,NE5=(1280,864),(1344,832)
SE1,SE2=(1344,1216),(1216,1344)
CC=[(1024,928),(1088,960),(1120,1024),(1088,1088),(1024,1120),(960,1088),(928,1024),(960,960)]
RR,WR=57,19
# walls, each running so that the floor loop below can chain them
exitL=P(1009,1430).L((1009,1306),(998,1295),(916,1295)).A((884,1330),SW2,1).A((878,1373),SW1,1)
swhall=P(861,1390).A((778,1339),SW1,1).A((750,1298),None,1,60).A((714,1272),None,1,60)
wcorW=P(649,1201).L((632,1186),(625,1174),(625,924),(634,914),(646,914),(655,924),(655,998),(666,1010),(736,1010)).A((787,1061),(736,1061),1,51).L((787,1088))
wcorE=P(750,1088).L((750,1050)).A((738,1038),(738,1050),0,12).L((666,1038),(655,1050),(655,1187))
swtop=P(719,1161).A((818,1164),SW4,1).A((884,1230),SW3,1).A((916,1265),SW2,1).L((998,1265),(1009,1254),(1009,1172))
swtop.A((974,1140),CC[4],1).A((908,1074),CC[5],1).A((908,974),CC[6],1).A((974,908),CC[7],1).A((1074,908),CC[0],1).A((1140,974),CC[1],1).A((1140,1074),CC[2],1).A((1074,1140),CC[3],1).A((1039,1172),CC[4],1)
swtop.L((1039,1254),(1050,1265),(1172,1265),(1187,1273),(1199,1293)).A((1254,1306),SE2,1).L((1266,1296),(1266,1258),(1274,1247),(1293,1234)).A((1298,1187),SE1,1)
ecor=P(1315,1170).A((1383,1178),SE1,1).L((1393,1168),(1393,1050),(1381,1038),(1332,1038)).A((1332,1010),(1280,1024),1).L((1381,1010),(1393,998),(1393,880),(1383,870)).A((1330,884),NE5,1).A((1230,884),NE4,1).A((1187,878),NE3,1)
npE=P(1170,861).A((1164,818),NE3,1).A((1164,718),NE2,1).A((1178,665),NE1,1).L((1168,655),(1050,655),(1039,666),(1039,704))
npW=npE.rev(); npW.pts=[mx(p) for p in npW.pts]; npW.seg=[None if g is None else (mx(g[0]),1-g[1],g[2]) for g in npW.seg]
nwS=P(861,878).A((818,884),NW3,1).A((719,887),NW4,1)
outer=P(714,776).A((750,750),None,1,60).A((778,709),None,1,60).A((849,653),NW1,1).L((861,633),(876,625),(1172,625),(1187,633),(1199,653)).A((1270,709),NE1,1).A((1298,750),None,1,60).A((1334,779),None,1,60).A((1395,849),NE5,1).L((1415,861),(1423,876),(1423,1172),(1415,1187),(1395,1199)).A((1306,1254),SE1,1).L((1294,1264),(1294,1302),(1286,1313),(1267,1326)).A((1178,1305),SE2,1).L((1168,1295),(1050,1295),(1039,1306),(1039,1430))
# pits, clockwise; the mouth is the part inside the hall
pit=[(878,861),(908,885),(918,891),(918,903),(903,918),(891,918),(885,908),(861,878),(858,874),(856,865),(865,856),(874,858)]
pits={'nw':pit,'ne':[mx(p) for p in pit],'sw':[(x,y+512) for x,y in pit],'se':[ro(p) for p in pit]}
def mouth(n):  # hall side, from the end next the lower outline point 7 to point 0
    q=pits[n]; return q[7:]+q[:1]
def L(ps): return P(*ps[0]).L(*ps[1:])
# spirals
def spir(c,s):  # s=1 north-west: from the east up, west, to the south; s=-1 its mirror
    cw=0 if s>0 else 1
    a=P(c[0]+RR,c[1]).A((c[0],c[1]+s*RR),c,cw,RR)
    b=P(c[0]+WR,c[1]).A((c[0],c[1]+s*WR),c,cw,WR)
    return a,b
rn,wn=spir(SPN,1); rs,ws=spir(SPS,-1)
hidden=P(649,1201).L((655,1216),(685,1216))
# floor of level 0: one loop
f=P(1009,1430).add(exitL).add(L(mouth('sw')).rev()).add(swhall)
f.A((761,1216),SPS,0,RR).L((723,1216)).A((685,1216),SPS,1,WR).L((655,1216),(649,1201))
f.add(wcorW).add(wcorE).A((704,1159),SPS,1,RR).A((719,1161),SPS,1,RR).add(swtop)
f.add(L(mouth('se')).rev()).add(ecor)
f.add(L(mouth('ne'))).add(npE).add(npW).add(L(mouth('nw')).rev()).add(nwS)
f.A((704,889),SPN,1,RR).L((704,851)).A((723,832),SPN,1,WR).L((761,832)).A((714,776),SPN,0,RR).add(outer)
def ann(a,b): return P(*a.pts[0]).add(a).add(b.rev())
sq='M966,966 L966,1082 L1082,1082 L1082,966 Z'
W='rm-s-wall_built'; F='rm-f-floor_built'
o=[]
def g(id,name,items): o.append('<g id="%s" data-name="%s">\n%s\n</g>'%(id,name,'\n'.join(items)))
def w(id,p,lay='walls',close=False,extra=''): return '<path id="%s" class="%s" data-layer="%s"%s d="%s"/>'%(id,W,lay,extra,p if isinstance(p,str) else p.d(close))
def fl(id,p,lay): return '<path id="%s" class="%s" data-layer="%s" d="%s"/>'%(id,F,lay,p)
g('ground-floor','Ground floor',[fl('floor-1',f.d(True)+' '+sq,'floor-L0'),
  w('wall-ta53e3',outer),w('wall-te974a',npW),w('wall-900',npE),w('wall-901',nwS),w('wall-t18886',ecor),
  w('wall-t1ca3c',swtop),w('wall-t529b4',exitL),w('wall-902',swhall),w('wall-t66b3a',sq.replace('Z','').strip()+' Z'),
  w('wall-903','M1009,686 L1015,686'),w('wall-904','M1033,686 L1039,686')])
g('west-corridor','West corridor',[w('wall-t69de4',wcorW),w('wall-905',wcorE),
  w('wall-906','M671,1010 L671,1015'),w('wall-907','M671,1033 L671,1038'),w('wall-908',hidden,'walls-hidden')])
g('spiral-north-west','North-west spiral stairs',[fl('floor-2',ann(rn,wn).d(True),'floor-L1'),w('wall-tb488a',P(761,832).A((719,887),SPN,0,RR)),w('wall-t02a5f',wn.L((704,889)))])
g('spiral-south-west','South-west spiral stairs',[fl('floor-3',ann(rs,ws).d(True),'floor-L1'),w('wall-tf6708',P(761,1216).A((719,1161),SPS,1,RR)),w('wall-tf0988',ws.L((704,1159)))])
ids={'nw':'wall-tbf419','ne':'wall-t9e959','sw':'wall-tc8914','se':'wall-t7deb7'}
g('grated-pits','Grated pits',[w(ids[k],L(pits[k]),close=True) for k in pits])
g('ways-out','Ways out',[fl('floor-4','M1009,1430 L1039,1430 L1039,1472 L1009,1472 Z','context').replace(' d=',' data-covered="no" d='),
  fl('floor-5','M1009,704 L1039,704 L1039,740 L1009,740 Z','context'),
  fl('floor-6','M750,1088 L787,1088 L787,1121 L750,1121 Z','context')])
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>\n'
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(o)+'\n</svg>'))
