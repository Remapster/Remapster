import re
W='rm-s-wall_built'; F='rm-f-floor_built'
S=27; T=9; R=6; C=9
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
def H(g,x0,x1,y): way(g,[(x0,y-C),(x1,y-C)],[(x0,y+C),(x1,y+C)])
def V(g,x,y0,y1): way(g,[(x-C,y0),(x-C,y1)],[(x+C,y0),(x+C,y1)])
def ctx(g,pts): el(g,F,'context',P(pts,True),' data-covered="no"')

grp('north-loop','North loop')
octagon('north-loop',960,768,'esw'); octagon('north-loop',1088,768,'esw')
octagon('north-loop',960,896,'ne'); octagon('north-loop',1088,896,'nwe')
H('north-loop',987,1061,768); H('north-loop',987,1061,896)
V('north-loop',960,795,869); V('north-loop',1088,795,869)
ctx('north-loop',[(933,759),(895,759),(895,777),(933,777)])
ctx('north-loop',[(1115,759),(1153,759),(1153,777),(1115,777)])

grp('west-loop','West loop')
octagon('west-loop',768,1024,'nes'); octagon('west-loop',896,1024,'sw')
octagon('west-loop',768,1152,'nes'); octagon('west-loop',896,1152,'nwe')
H('west-loop',795,869,1024); H('west-loop',795,869,1152)
V('west-loop',768,1051,1125); V('west-loop',896,1051,1125)
ctx('west-loop',[(759,997),(759,959),(777,959),(777,997)])
way('west-loop',[(759,1179),(759,1207),(664,1207),(664,1210)],[(777,1179),(777,1225),(664,1225),(664,1222)])
ctx('west-loop',[(664,1207),(626,1207),(626,1225),(664,1225)])

grp('middle-hall','Middle hall')
g='middle-hall'
octagon(g,1152,960,'new')
way(g,[(1115,887),(1161,887),(1161,933)],[(1115,905),(1143,905),(1143,933)])
way(g,[(1125,951),(1079,951),(1079,1092),(1096,1109)],[(1125,969),(1097,969),(1097,1084),(1109,1096)])
way(g,[(1179,951),(1225,951),(1225,1064),(1222,1064),(1222,1069)],[(1179,969),(1207,969),(1207,1064),(1210,1064),(1210,1069)])

grp('south-west-hall','South-west hall')
g='south-west-hall'
octagon(g,960,1216,'ne')
way(g,[(923,1143),(969,1143),(969,1189)],[(923,1161),(951,1161),(951,1189)])
way(g,[(987,1207),(1064,1207),(1064,1210),(1069,1210)],[(987,1225),(1064,1225),(1064,1222),(1069,1222)])

grp('great-hall','Great hall')
g='great-hall'
nw=[(1107,1098),(1123,1082),(1172,1082),(1190,1069),(1210,1069)]
ea=[(1222,1069),(1235,1069),(1235,1114),(1222,1132),(1222,1172),(1235,1190),(1235,1210)]
so=[(1235,1222),(1235,1235),(1190,1235),(1172,1222),(1132,1222),(1114,1235),(1069,1235),(1069,1222)]
we=[(1069,1210),(1069,1190),(1082,1172),(1082,1123),(1098,1107)]
el(g,F,'floor-L0',P([p for p in nw+ea+so+we if p not in[(1210,1069),(1222,1069),(1235,1210),(1235,1222),(1069,1222),(1069,1210)]],True))
for r in (nw,ea,so,we): el(g,W,'walls',P(r))

grp('south-east-hall','South-east hall')
g='south-east-hall'
way(g,[(1235,1210),(1240,1210),(1240,1207),(1289,1207),(1289,1253)],[(1235,1222),(1240,1222),(1240,1225),(1271,1225),(1271,1253)])
octagon(g,1280,1280,'n')


old=open('out/drawing.svg').read()
for k in G:
    a=old.index('<g id="%s"'%k); b=old.index('</g>',a)
    ln=re.findall(r'<path [^>]*/>',old[a:b])
    extra=[l for l in ln if 'ledge-' in l]; ln=[l for l in ln if 'ledge-' not in l]
    assert len(ln)==len(G[k]),(k,len(ln),len(G[k]))
    new=[]
    for o,e in zip(ln,G[k]):
        L=re.search('data-layer="[^"]*"',o)[0]; assert L in e
        new.append(re.sub('id="[^"]*"',re.search(' id="[^"]*"',o)[0].strip(),e,count=1))
    old=old[:a]+'<g id="%s" data-name="%s">\n%s\n'%(k,names[k],'\n'.join(new+extra))+old[b:]
open('out/drawing.svg','w').write(old)
