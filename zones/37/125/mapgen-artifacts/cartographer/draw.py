"""Draws out/drawing.svg: west half by hand on the traced corners, east half mirrored or shifted."""
import re
head=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
n=[0]; ledn=[0]; out=[]; used=set()
def pts(p,close=False): return 'M'+' L'.join('%d,%d'%q for q in p)+(' Z' if close else '')
def wall(p,id=None,led=False,layer='walls',extra='',close=False):
    if id and id not in used:
        i=('ledge-' if led else 'wall-')+id; used.add(id)
    else:
        n[0]+=1; i=('ledge-%d' if led else 'wall-%d')%n[0]
    return '  <path id="%s" class="rm-s-wall_built" data-layer="%s"%s d="%s"/>'%(i,layer,extra,pts(p,close))
fn=[0]
def floor(p,layer='floor-L0',hole=None):
    fn[0]+=1
    d=pts(p,True)+(' '+pts(hole,True) if hole else '')
    return '  <path id="floor-%d" class="rm-f-floor_built" data-layer="%s" fill-rule="evenodd" d="%s"/>'%(fn[0],layer,d)
def area(id,name,items): out.append('<g id="%s" data-name="%s">\n%s\n</g>'%(id,name,'\n'.join(items)))
mx=lambda p:[(2048-x,y) for x,y in p]
my=lambda p:[(x,1984-y) for x,y in p]       # corner halls, centre rooms
mc=lambda p:[(1856-x,y) for x,y in p]       # about x 928
ms=lambda p:[(x,2176-y) for x,y in p]       # north cross halls to south cross halls
sh=lambda p:[(x+192,y) for x,y in p]
I=lambda p:p
def comp(*f):
    def g(p):
        for k in f: p=k(p)
        return p
    return g

# --- north hall
W=[(909,704),(909,666),(899,656),(880,656),(870,646),(870,570),(890,550),(918,550),(928,540),(928,464),(918,454),(918,426),(938,406),(966,406),(976,416)]
S=[(947,704),(947,666),(957,656),(976,656),(986,646),(986,616),(994,608)]
it=[floor(W+mx(W)[::-1]+mx(S)+S[::-1])]
it+=[wall(W+mx(W)[::-1],'t5428a'), wall(S+mx(S)[::-1],'t5354d')]
for f in (I,mx):
    it+=[wall(f([(870,598),(936,598)]),led=True), wall(f([(922,627),(986,627)]),'te8d0d',True)]
it+=[wall([(986,454),(1062,454)],'tb91f9',True),wall([(966,474),(966,550)],'t2d50f',True),
     wall([(1082,474),(1082,550)],'tf83f8',True),wall([(986,570),(1062,570)],'tbe604',True)]
area('north-hall','North hall',it)

# --- cross halls
def cross(f,ids,westend,south=False):
    # f maps the north-west cross hall (middle 928, joints at 832, 1024, 704, 896)
    tl=[(832,781),(899,781),(909,771),(909,704)]
    bl=[(832,819),(845,819),(851,825),(851,858),(870,877),(909,877)]
    r=[floor(f(tl+mc(tl)[::-1]+mc(bl)+[(947,896),(909,896)]+bl[::-1]))]
    r+=[wall(f(tl),ids[0]),wall(f(mc(tl)),ids[1]),wall(f(bl),ids[2]),wall(f(mc(bl)),ids[3])]
    for g in (I,mc): r+=[wall(f(g([(909,828),(909,896),(916,896)])))]
    if not south:
        r+=[wall(f([(909,704),(916,704)])),wall(f([(947,704),(940,704)]))]
    return r
jw=lambda x,y0,y1:[wall([(x,y0),(x,y0+7)]),wall([(x,y1),(x,y1-7)])]
a=cross(I,('t5fd00',None,'t3bc83','t7378c'),0); a+=jw(832,781,819)+jw(1024,781,819)
area('north-west-cross-hall','North-west cross hall',a)
a=cross(sh,(None,'t29cba',None,'tb5cc3'),0); a+=jw(1216,781,819)
area('north-east-cross-hall','North-east cross hall',a)
a=cross(ms,('tfdff3','t2a425','tb8f26','t7b008'),1,True); a+=jw(1024,1357,1395)+[wall([(832,1357),(832,1395)],'t9ef19')]
area('south-west-cross-hall','South-west cross hall',a)
a=cross(comp(sh,ms),(None,'te1b23',None,None),0,True)+[wall([(1216,1357),(1216,1395)])]
area('south-east-cross-hall','South-east cross hall',a)

# --- corner halls
def corner(f,ids):
    o=[(832,781),(813,781),(803,771),(803,723),(794,714),(678,714),(650,742),(650,858),(659,867),(707,867),(717,877),(717,896),(724,896)]
    i=[(748,896),(755,896),(755,829),(765,819),(832,819)]
    return [floor(f(o+i)),wall(f(o),ids[0]),wall(f(i),ids[1]),
      wall(f([(767,752),(803,752)]),led=True),wall(f([(688,830),(688,867)]),led=True),
      wall(f([(767,781),(735,781),(717,799),(717,832)]),ids[2],True)]
area('north-west-corner-hall','North-west corner hall',corner(I,('t09a9d',None,'t45df2')))
area('north-east-corner-hall','North-east corner hall',corner(mx,('t21df6','teba42','t46bc3')))
area('south-west-corner-hall','South-west corner hall',corner(my,('tb6511','tf9ed8','t465f9')))
area('south-east-corner-hall','South-east corner hall',corner(comp(my,mx),('t17b5e','t923ea','td7945')))

# --- west and east halls with their balconies
def side(f,ids):
    o=[(724,896),(724,906),(669,906),(650,925)]
    o=o+my(o)[::-1]
    t=[(748,896),(748,906),(758,906),(758,954),(747,954)]
    b=[(747,954),(713,954),(703,959),(698,970)]; b=b+my(b)[::-1]
    h=[(747,964),(716,964),(707,973)]; h=h+my(h)[::-1]
    return [floor(f(o+my(t)+t[::-1])),floor(f(b+[(747,1004),(755,1004),(755,980),(747,980)]),'floor-L1'),
      wall(f(o),ids[0]),wall(f(t+[(747,980),(763,980)])),wall(f(my(t+[(747,980),(763,980)]))),
      wall(f(b),ids[1],True),wall(f(h),layer='walls-hidden')]
area('west-hall','West hall',side(I,('t935dc','t59e11')))
area('east-hall','East hall',side(mx,('t9ca4c','t4beb5')))

# --- the three small rooms on each side
def small(f,ids):
    q=[(782,970),(782,956),(772,956),(772,942),(766,942),(766,928),(772,928),(772,913),(782,913),(782,906),(806,906),(806,913),(815,913),(815,922),(822,922),(822,946),(815,946),(815,956),(806,956),(806,970)]
    c=[(763,980),(763,970),(782,970)]; e=[(806,970),(824,970),(824,980),(833,980)]
    m=c+e
    r=[floor(f(q)),floor(f(my(q))),floor(f([(755,980)]+m+my(m)[::-1]+[(755,1004)]))]
    return r+[wall(f(c+q[1:]+e[1:]),ids[0]),wall(f(my(c+q[1:]+e[1:])),ids[1])]
area('west-rooms','West rooms',small(I,('t14fa3','t1acfd')))
area('east-rooms','East rooms',small(mx,('t5c567','t45ab1')))

# --- great hall
nw=[(833,980),(833,934),(851,934),(861,925),(916,925),(916,896)]
mid=[(940,896),(940,925),(1108,925),(1108,896)]
top=nw+mid+mx(nw)[::-1]
it=[floor(top+my(top)[::-1]),wall(nw,'tda609'),wall(mid),wall(mx(nw)),wall(my(nw)),wall(my(mid)),wall(comp(my,mx)(nw))]
area('great-hall','Great hall',it)

# --- square halls
def square(f,ids,first):
    mv=lambda p:[(x,2368-y) for x,y in p]
    u=[(916,1088),(909,1088),(909,1101),(903,1107),(861,1107),(851,1117),(851,1126),(844,1136),(844,1165),(832,1165)]
    R=mc
    lo=mv(u)
    r=[floor(f(u+lo[::-1]+R(lo)+R(u)[::-1]))]
    r+=[wall(f(u),ids[0]),wall(f(R(u)),ids[1]),wall(f(lo),ids[2]),wall(f(R(lo)),ids[3])]
    r+=[floor(f([(844,1146),(880,1146),(880,1165),(844,1165)]),'floor-L1'),floor(f([(976,1203),(1012,1203),(1012,1222),(976,1222)]),'floor-L1')]
    n1=[(886,1136),(918,1136),(923,1140),(933,1140),(938,1136),(1012,1136)]
    r+=[wall(f(n1),ids[4],True),wall(f(R(mv(n1))),None,True)]
    w1=[(844,1165),(909,1165),(909,1203),(886,1203)]
    r+=[wall(f(w1),ids[5],True),wall(f(R(mv(w1))),ids[6],True)]
    h=[(844,1155),(880,1155),(880,1165)]
    r+=[wall(f(h),layer='walls-hidden'),wall(f(R(mv(h))),layer='walls-hidden')]
    if first: r+=jw(832,1165,1203)
    r+=jw(f([(1024,0)])[0][0],1165,1203)
    return r
area('west-square-hall','West square hall',square(I,(None,'t9dfdf','t7ddaa','t4faec','tfec7c','teddcc','t75c74'),True))
area('east-square-hall','East square hall',square(sh,(None,'tcc22a','tee3dd','td8ac8',None,'t963d7','ta922c'),False))

# --- portals
def portal(f,ids):
    L=[(914,1472),(905,1472),(905,1541),(895,1541),(873,1582),(904,1638)]
    o=L+mc(L)[::-1]
    ring=[(918,1570),(911,1577),(909,1586),(911,1595),(918,1603),(928,1605)]
    ring=ring+mc(ring)[::-1][1:]
    P=[(918,1550),(905,1559),(893,1582),(914,1620)]; P=P+mc(P)[::-1]
    pit=P+ring[::-1]
    walk=[(918,1541),(938,1541)]+ring[::-1]
    fl=[floor(f(o),hole=f(pit)),floor(f(walk),'floor-L1')]
    return fl+[wall(f(o),ids),wall(f(pit),extra=' data-pit="1"',close=True),
      wall(f([(918,1520),(918,1550)])),wall(f(mc([(918,1520),(918,1550)])))]
area('west-portal','West portal',portal(I,'t2d7f4'))
area('east-portal','East portal',portal(sh,None))
open('out/drawing.svg','w').write(head+'\n'.join(out)+'\n</svg>\n')
