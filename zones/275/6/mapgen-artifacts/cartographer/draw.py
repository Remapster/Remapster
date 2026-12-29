import re
W='rm-s-wall_built'; F='rm-f-floor_built'
S=23; T=14; R=6
G={}; n=[0]; names={}
def grp(g,name): names[g]=name; G[g]=[]
def P(pts,close=False): return 'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if close else '')
def el(g,cls,layer,d,extra=''):
    n[0]+=1; pre={'walls':'wall','floor-L0':'floor','context':'floor'}[layer]
    G[g].append('<path id="%s-%d" class="%s" data-layer="%s"%s d="%s"/>'%(pre,n[0],cls,layer,extra,d))
def octagon(g,cx,cy,doors):
    # clockwise from the north side; each side: two corners, and its door's two edges
    side={'n':[(-T,-S),(-R,-S),(R,-S),(T,-S)],'e':[(S,-T),(S,-R),(S,R),(S,T)],
          's':[(T,S),(R,S),(-R,S),(-T,S)],'w':[(-S,T),(-S,R),(-S,-R),(-S,-T)]}
    al=[p for s in 'nesw' for p in (side[s][0],side[s][3])]
    mv=lambda ps:[(cx+x,cy+y) for x,y in ps]
    el(g,F,'floor-L0',P(mv(al),True))
    runs=[]; cur=[]
    for s in 'nesw':
        q=side[s]
        if s in doors: cur+=[q[0],q[1]]; runs.append(cur); cur=[q[2],q[3]]
        else: cur+=[q[0],q[3]]
    runs[0]=cur+runs[0]
    for r in runs: el(g,W,'walls',P(mv(r)))
def way(g,a,b):
    """corridor: its two sides, in the same direction"""
    el(g,F,'floor-L0',P(a+b[::-1],True)); el(g,W,'walls',P(a)); el(g,W,'walls',P(b))
def H(g,x0,x1,y): way(g,[(x0,y-R),(x1,y-R)],[(x0,y+R),(x1,y+R)])
def V(g,x,y0,y1): way(g,[(x-R,y0),(x-R,y1)],[(x+R,y0),(x+R,y1)])
def ctx(g,pts): el(g,F,'context',P(pts,True),' data-covered="no"')

grp('north-loop','North loop')
octagon('north-loop',960,768,'esw'); octagon('north-loop',1088,768,'esw')
octagon('north-loop',960,896,'ne'); octagon('north-loop',1088,896,'nwe')
H('north-loop',983,1065,768); H('north-loop',983,1065,896)
V('north-loop',960,791,873); V('north-loop',1088,791,873)
ctx('north-loop',[(937,762),(899,762),(899,774),(937,774)])
ctx('north-loop',[(1111,762),(1149,762),(1149,774),(1111,774)])

grp('west-loop','West loop')
octagon('west-loop',768,1024,'nes'); octagon('west-loop',896,1024,'sw')
octagon('west-loop',768,1152,'nes'); octagon('west-loop',896,1152,'nwe')
H('west-loop',791,873,1024); H('west-loop',791,873,1152)
V('west-loop',768,1047,1129); V('west-loop',896,1047,1129)
ctx('west-loop',[(762,1001),(762,963),(774,963),(774,1001)])
way('west-loop',[(762,1175),(762,1210),(664,1210)],[(774,1175),(774,1222),(664,1222)])
ctx('west-loop',[(664,1210),(628,1210),(628,1222),(664,1222)])

grp('middle-hall','Middle hall')
g='middle-hall'
octagon(g,1152,960,'new')
way(g,[(1111,890),(1158,890),(1158,937)],[(1111,902),(1146,902),(1146,937)])
way(g,[(1129,954),(1082,954),(1082,1090),(1098,1106)],[(1129,966),(1094,966),(1094,1086),(1106,1098)])
way(g,[(1175,954),(1222,954),(1222,1069)],[(1175,966),(1210,966),(1210,1069)])

grp('south-west-hall','South-west hall')
g='south-west-hall'
octagon(g,960,1216,'ne')
way(g,[(919,1146),(966,1146),(966,1193)],[(919,1158),(954,1158),(954,1193)])
H(g,983,1069,1216)

grp('great-hall','Great hall')
g='great-hall'
nw=[(1106,1098),(1122,1082),(1172,1082),(1190,1069),(1210,1069)]
ea=[(1222,1069),(1235,1069),(1235,1114),(1222,1132),(1222,1172),(1235,1190),(1235,1210)]
so=[(1235,1222),(1235,1235),(1190,1235),(1172,1222),(1132,1222),(1114,1235),(1069,1235),(1069,1222)]
we=[(1069,1210),(1069,1190),(1082,1172),(1082,1122),(1098,1106)]
el(g,F,'floor-L0',P([p for p in nw+ea+so+we if p not in[(1210,1069),(1222,1069),(1235,1210),(1235,1222),(1069,1222),(1069,1210)]],True))
for r in (nw,ea,so,we): el(g,W,'walls',P(r))

grp('south-east-hall','South-east hall')
g='south-east-hall'
way(g,[(1235,1210),(1286,1210),(1286,1257)],[(1235,1222),(1274,1222),(1274,1257)])
octagon(g,1280,1280,'n')


def pts(d): return [tuple(map(int,m)) for m in re.findall(r'(-?\d+),(-?\d+)',d)]
def seg(p,a,b):
    L=(b[0]-a[0])**2+(b[1]-a[1])**2; t=max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/L))
    return ((p[0]-a[0]-t*(b[0]-a[0]))**2+(p[1]-a[1]-t*(b[1]-a[1]))**2)**.5
def off(p,l): return min(seg(p,a,b) for a,b in zip(l,l[1:]))
def samples(l):
    for a,b in zip(l,l[1:]):
        k=int(max(abs(a[0]-b[0]),abs(a[1]-b[1])));
        for i in range(k+1): yield (a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k)
tr={m[0]:pts(m[1]) for m in re.findall(r'<path id="(wall-t\w+)".*? d="([^"]*)"',open('walls.svg').read())}
used={}
mine=[(g,i,pts(e)) for g in G for i,e in enumerate(G[g]) if 'data-layer="walls"' in e]
cand=[]
for g,i,l in mine:
    for k,t in tr.items():
        a=list(samples(l)); c=sum(off(p,t)<=7 for p in a)/len(a); b=list(samples(t)); d=sum(off(p,l)<=7 for p in b)/len(b)
        if c>.6 and d>.6: cand.append((c*d,g,i,k))
for q,g,i,k in sorted(cand,reverse=True):
    if (g,i) in used or k in used.values(): continue
    used[g,i]=k; G[g][i]=re.sub('id="[^"]*"','id="%s"'%k,G[g][i])
print(len(mine),'walls',len(used),'with a traced id')
s=open('drawing.svg').read()
body=''.join('<g id="%s" data-name="%s">\n%s\n</g>\n'%(k,names[k],'\n'.join(v)) for k,v in G.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
