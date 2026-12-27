import re,math,json
from shapely.geometry import Polygon,LineString,Point
s=open('walls.svg').read(); T={};A={}
for m in re.finditer(r'<path id="(wall-t\w+)"([^>]*?) d="([^"]+)"',s):
    T[m[1][6:]]=[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[3])]
    A[m[1][6:]]=dict(re.findall(r'(data-[\w-]+)="([^"]*)"',m[2]))
def f(i,a=None,b=None): # traced line, from point a to point b
    p=T[i]; i0=p.index(a) if a else 0; i1=p.index(b) if b else len(p)-1
    return p[i0:i1+1] if i0<=i1 else p[i1:i0+1][::-1]
def r(i): return T[i][::-1]
def dist(a,b): return math.hypot(a[0]-b[0],a[1]-b[1])
def blunt(p,closed=False):
    # points closer than 4 px go, tips sharper than 80 deg are cut, then RDP 1.1
    n=len(p); out=[]
    for i,q in enumerate(p):
        if not closed and i in(0,n-1): out.append(q);continue
        a,b=p[i-1],p[(i+1)%n]
        v,w=(a[0]-q[0],a[1]-q[1]),(b[0]-q[0],b[1]-q[1]); lv,lw=math.hypot(*v),math.hypot(*w)
        if lv<.1 or lw<.1: continue
        ang=math.degrees(math.acos(max(-1,min(1,(v[0]*w[0]+v[1]*w[1])/lv/lw))))
        if ang<85 and max(lv,lw)>5:
            for u,l in((v,lv),(w,lw)):
                k=min(5,l*.45)/l; out.append((round(q[0]+u[0]*k),round(q[1]+u[1]*k)))
        else: out.append(q)
    return out
def simp(p,closed=False):
    p=[q for i,q in enumerate(p) if i==0 or q!=p[i-1]]
    if closed:
        if p[0]==p[-1]: p=p[:-1]
        p=blunt(p,True); h=len(p)//2
        a=list(LineString(p[:h+1]).simplify(1.1).coords); b=list(LineString(p[h:]+p[:1]).simplify(1.1).coords)
        q=a[:-1]+b[:-1]
    else: q=list(LineString(blunt(p)).simplify(1.1).coords)
    return [(round(x),round(y)) for x,y in q]
W=[] # area, main id, joined ids, points, closed
def add(area,main,joined,p,closed=False):
    q=simp(p,closed); W.append((area,main,joined,q,closed)); return q
H='highlands';G='southern-gorges';E='eastern-gorge';L='hills'
w1=add(H,'60383',['3daf2'],[(887,346)]+f('60383',(887,348),(636,793))+f('3daf2',None,(472,963)))
w2=add(H,'ac84d',['3ff20'],[(476,969)]+f('ac84d',(481,968))+[(811,1427),(816,1431)])
w3=add(G,'f5369',['eeb85'],[(816,1431)]+T['f5369'][:-1]+[(884,1422)]+T['eeb85'][:-1]+[(903,1400)])
w4=add(G,'01677',[],T['01677']+[(920,1504)])
w5=add(G,'5ffb9',[],T['5ffb9']+[(1004,1511)])
w6=add(G,'efdd0',['93ae7','3ed61'],[(1004,1511)]+T['efdd0'][1:]+r('93ae7')+T['3ed61']+[(1098,1546)])
w7=add(G,'be329',[],[(1111,1546)]+f('be329',(1111,1543),(1047,1402))+[(1046,1397)])
w8=add(G,'49ecb',[],T['49ecb'][1:-1])
w9=add(G,'82e15',[],T['82e15'][:-1]+[(1279,1300)])
w10=add(E,'2fae2',['74abe','77ac1','7bbc6'],[(1279,1300)]+T['74abe'][1:]+r('77ac1')+r('2fae2')+[(1331,1206),(1335,1202),(1335,1183),(1339,1170),(1350,1171)])
w11=add(H,'e91fe',[],f('e91fe',None,(1578,893)))
w12=add(H,'e58fc',[],f('e58fc',(1570,888))+[(1450,454)])
w13=add(H,'0696b',[],[(1434,454)]+f('0696b',(1434,459),(902,340))[:-1]+[(902,346)])
outer=[w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13]
# the massif between the plain and the gorges
m1=add(H,'5fb04',[],[(905,1246)]+T['5fb04']+[(1161,1002)])
m2=add(H,'cb1d0',[],r('cb1d0')[::1][::-1][::-1][::-1] if 0 else T['cb1d0'][::-1]+[(1290,1222)])if 0 else add(H,'cb1d0',[],[(1161,1002)]+T['cb1d0'][::-1][1:]+[(1291,1220)])
m3=add(E,'9f734',['cc4aa','18314','8b946'],[(1291,1220)]+r('9f734')[1:]+[(1229,1225),(1225,1229),(1225,1233)]+T['18314']+[(1225,1299),(1230,1302),(1239,1301)])
m4=add(G,'d11e3',['72f51'],T['d11e3']+T['72f51'][1:]+[(1112,1355),(1102,1354)])
m5=add(G,'5ccad',['f80d5','69e35','0066f'],r('f80d5')+[(1079,1349)]+r('5ccad')+[(1035,1322)]+r('0066f'))
m6=add(G,'d8c17',['d5295','06a7f'],[(1032,1349)]+r('d5295')+r('d8c17')+[(938,1358),(937,1367)])
m7=add(G,'15969',['77167','32b93'],r('15969')+r('77167')[1:]+[(823,1415),(826,1405),(821,1406)][0:1]+[(821,1406)])
m8=add(H,'d0457',[],T['d0457'])
mass=[m1,m2,m3,m4,m5,m6,m7,m8]
g1=add(G,'9e9dd',['be064'],[(1034,1422),(1037,1428),(1035,1440)]+T['9e9dd']+[(922,1462)])
g2=add(G,'285d9',['d086b'],T['285d9']+T['d086b']+[(1037,1363)])
g3=add(G,'24261',['47b84','00c07'],r('24261')+T['47b84'][:-1]+[(1034,1394)]+T['00c07'][:-1])
gi=[g1,g2,g3]
def ring(ps):
    o=[]
    for p in ps:
        for q in p:
            if not o or o[-1]!=q: o.append(q)
    return o[:-1] if o[0]==o[-1] else o
h1=add(L,'0bfb8',[],T['0bfb8'],True); h2=add(L,'944fc',[],T['944fc'],True); h3=add(L,'5469c',[],T['5469c'],True)
b=T['b0703']; h4=add(L,'b0703',[],f('b0703',(931,840),(938,835)))
rocks=[('9c9c4',[(921,672),(925,669),(930,668),(931,662),(935,660),(938,664),(938,668),(935,672),(934,678),(923,680),(920,677)]),
 ('auto',[(819,801),(825,799),(830,802),(830,808),(828,812),(822,812),(818,807)]),
 ('auto',[(829,812),(833,811),(836,815),(834,819),(830,818)]),('auto',[(823,821),(826,819),(829,822),(828,826),(824,826)]),
 ('c2ebd',[(947,1592),(950,1590),(954,1592),(954,1597),(949,1598)]),('38113',[(675,1173),(679,1170),(683,1173),(681,1178),(676,1178)]),
 ('0269f',[(646,1031),(648,1027),(653,1028),(653,1032),(649,1034)])]
def d(p,z=True): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
holes=[ring(mass),ring(gi),h1,h2,h3,h4]+[p for _,p in rocks]
out=ring(outer)
P=Polygon(out,holes); print('valid',P.is_valid,P.area)
from shapely.validation import explain_validity; print(explain_validity(P))
for n,p in [('outer',out)]+[(f'h{i}',x) for i,x in enumerate(holes)]:
    if not Polygon(p).is_valid: print(n,explain_validity(Polygon(p)))
g={k:[] for k in (H,L,G,E,'caves','exits')}
g[H].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(d(p) for p in [out]+holes)}"/>')
g['caves']+=[ # two blind tunnels, sides dashed
 '<path id="floor-2" class="rm-f-paper" data-layer="floor-L0" d="M472,963 L462,970 L452,971 L453,976 L464,975 L469,973 L476,969 Z"/>',
 '<path id="floor-3" class="rm-f-paper" data-layer="floor-L0" d="M931,840 L938,850 L939,860 L944,859 L943,847 L938,835 Z"/>',
 '<path id="wall-t95c32" class="rm-s-trail" data-layer="walls" data-trace="covered" d="M472,963 L462,970 L452,971 L453,976 L464,975 L469,973 L476,969"/>',
 '<path id="wall-901" class="rm-s-trail" data-layer="walls" d="M931,840 L938,850 L939,860 L944,859 L943,847 L938,835"/>']
ctx=[('floor-4','yes' and None,[(902,346),(903,330),(903,312),(878,312),(879,334),(886,343),(887,346)]),
 ('floor-5',None,[(1434,454),(1432,445),(1430,436),(1430,420),(1447,420),(1446,429),(1448,443),(1450,454)]),
 ('floor-6',None,[(1111,1546),(1111,1548),(1126,1550),(1128,1571),(1126,1588),(1127,1602),(1111,1602),(1114,1582),(1112,1568),(1107,1563),(1098,1555),(1098,1546)]),
 ('floor-7','yes',[(1570,888),(1579,882),(1587,880),(1596,879),(1608,879),(1608,885),(1596,885),(1587,887),(1578,893)])]
for i,c,p in ctx: g['exits'].append(f'<path id="{i}" class="rm-f-floor_field" data-layer="context"'+(f' data-covered="{c}"' if c else '')+f' d="{d(p)}"/>')
for a,i,j,p,c in W:
    at=''.join(f' {k}="{v}"' for k,v in A[i].items() if k in('data-trace','data-also','data-h'))
    jj=f' data-joined="{" ".join("wall-t"+x for x in j)}"' if j else ''
    g[a].append(f'<path id="wall-t{i}" class="rm-s-wall" data-layer="walls"{at}{jj} d="{d(p,c)}"/>')
n=910
for i,p in rocks:
    if i=='auto': n+=1; k=f'wall-{n}'; at=''
    else: k='wall-t'+i; at=f' data-trace="{A[i]["data-trace"]}"'
    g[L].append(f'<path id="{k}" class="rm-s-wall" data-layer="walls"{at} d="{d(p)}"/>')
N={H:'Konschtat Highlands',L:'Hills and rocks',G:'Southern gorges',E:'Eastern gorge','caves':'Blind caves','exits':'Exits'}
o=open('out/drawing.svg').read(); head=o[:o.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{k}" data-name="{N[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in g.items())+'\n</svg>\n')
print(sum(len(w[3]) for w in W),'points')
