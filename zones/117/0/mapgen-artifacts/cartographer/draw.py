import sys,re; sys.path.insert(0,'scratch')
from build import *
from shapely.geometry import *
from shapely.ops import unary_union,linemerge
from shapely import LineString
m=P.difference(TW).difference(TM); m=max(getattr(m,'geoms',[m]),key=lambda g:g.area)
m=m.buffer(-2).buffer(4.5).buffer(-2.5); m=max(getattr(m,'geoms',[m]),key=lambda g:g.area)
r=4.8; o=m.buffer(-r).buffer(r+.05); parts=list(getattr(o,'geoms',[o])); d=m.difference(o)
add=[g.buffer(1.8) for g in getattr(d,'geoms',[d]) if sum(p.distance(g)<.2 for p in parts)>1]
m=unary_union([m]+add).buffer(1).buffer(-1)
R=lambda c:[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
def rnd(r): return R([(round(x),round(y)) for x,y in r.simplify(1.3).coords])
main=Polygon(rnd(m.exterior),[rnd(r) for r in m.interiors if Polygon(r).area>120]); assert main.is_valid
# exits: cut, whole px
ex={}; floor=main
def rp(g):
    g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
    f=lambda r:R([(round(x),round(y)) for x,y in r.coords]); return Polygon(f(g.exterior),[f(r) for r in g.interiors])
for k,b in EX.items(): ex[k]=rp(main.intersection(b)); floor=floor.difference(b)
floor=rp(floor)
e=list(floor.exterior.coords)[:-1]
i=e.index((665,679)); e[i:i+1]=[(664,676),(669,680)] if e[i-1][1]<679 else [(669,680),(664,676)]
i=e.index((1384,609)); j=e.index((1383,598)); print(i,j); e.insert(max(i,j),(1384,605))
floor=Polygon(e,floor.interiors); assert floor.is_valid
# crag, built foot
crag=[(1117,714),(1120,710),(1120,680),(1127,672),(1161,672),(1164,657),(1162,640),(1165,624),(1162,608),(1167,592),(1169,592),(1174,608),(1171,624),(1174,640),(1172,657),(1175,672),(1209,672),(1216,680),(1216,710),(1219,714),(1220,720),(1219,726),(1216,730),(1216,761),(1209,768),(1178,768),(1174,771),(1168,772),(1162,771),(1158,768),(1127,768),(1120,761),(1120,730),(1117,726),(1116,720)]
feet=[[(1101,653),(1110,653),(1117,662),(1116,668),(1110,669),(1101,662)],[(1235,653),(1235,662),(1226,669),(1220,667),(1220,662),(1226,653)],
[(1101,787),(1101,778),(1110,771),(1116,772),(1117,778),(1111,787)],[(1235,787),(1235,778),(1226,771),(1220,772),(1220,778),(1225,787)]]
fl=Polygon(floor.exterior,list(floor.interiors)+[LinearRing(x) for x in [crag]+feet]); assert fl.is_valid
def dring(c): c=[(int(x),int(y)) for x,y in c]; c=c[:-1] if c[0]==c[-1] else c; return 'M'+' L'.join(f'{x},{y}' for x,y in c)+' Z'
def dline(c): return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in c)
def dpoly(p):
    from shapely.geometry.polygon import orient; p=orient(p); return ' '.join(dring(r.coords) for r in [p.exterior,*p.interiors])
# traced ids
T={}
for i,dd in re.findall(r'<path id="([^"]+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',dd)]
    if len(pts)>1: T[i]=LineString(pts)
used=set()
def name(line,kind='wall'):
    b=line.buffer(4); best=max((( t.intersection(b).length,i) for i,t in T.items() if i not in used),default=(0,''))
    if best[0]<5: return None
    used.add(best[1]); return best[1].replace('wall-',kind+'-') 
n=[0]
def el(did,cls,layer,d,extra=''): return f'<path id="{did}" class="{cls}" data-layer="{layer}" d="{d}"{extra}/>'
def wall(c,cls='rm-s-wall',kind='wall',layer='walls'):
    i=name(LineString(c),kind)
    if not i: n[0]+=1; i=f'{kind}-{n[0]}'
    return el(i,cls,layer,dline(c))
G={k:[] for k in ['canyon','ahropahgo-pass','channel','crag-of-mea','tunnel-west','tunnel-maze']+list(ex)}
G['canyon'].append(el('floor-1','rm-f-floor_field','floor-L0',dpoly(fl)))
# tunnels: covered ways
tw_w=[(664,677),(660,687),(653,693),(641,698),(633,697),(630,690),(626,688),(620,691),(620,695),(626,701),(642,703),(654,699),(664,690),(668,679)]
tm_l=[(1380,600),(1384,590),(1394,581),(1406,577),(1417,578),(1423,569),(1428,566),(1429,558),(1427,552),(1421,544)]
tm_r=[(1384,601),(1390,591),(1397,586),(1407,582),(1421,584),(1424,583)]  # split below
json_=0
# walls: rings minus openings
open_=unary_union([ex[k].buffer(.6) for k in ex]+[Point(666,679).buffer(0)])
def rot(ring,near):
    c=list(ring.coords)[:-1]; i=min(range(len(c)),key=lambda i:Point(c[i]).distance(Point(near))); return c[i:]+c[:i]+[c[i]]
B=[(k,ex[k].boundary) for k in ex]
ext=list(floor.exterior.coords)
mouths=[]
for k in ex:
    ov=[ (ext[i],ext[i+1]) for i in range(len(ext)-1) if LineString([ext[i],ext[i+1]]).intersection(ex[k].buffer(.7)).length>5 and ex[k].buffer(.7).covers(LineString([ext[i],ext[i+1]]))]
    print(k,ov); mouths+=ov
cw=list(ext[:-1])
near=lambda p:min(cw,key=lambda q:Point(p).distance(Point(q)))
twm=(near((664,676)),near((669,680))); tmm=(near((1383,598)),near((1384,605))); print('tunnel mouths',twm,tmm)
splits=[near(p) for p in [(954,1165),(1128,1149)]]; print(splits)
def openseg(a,b):
    for u,v in mouths+[twm,tmm]:
        iu,iv=cw.index(u),cw.index(v); ia,ib=cw.index(a),cw.index(b); L=len(cw)
        for s,e in ((iu,iv),(iv,iu)):
            if (e-s)%L<=4 and (ia-s)%L<(e-s)%L: return True
    return False
lines=[];cur=[]
L=len(cw); st=cw.index(mouths[0][0]); seq=cw[st:]+cw[:st]+[cw[st]]
for a,b in zip(seq,seq[1:]):
    if openseg(a,b):
        if cur: lines.append(cur); cur=[]
        continue
    if not cur: cur=[a]
    cur.append(b)
    if b in splits or len(cur)>60: lines.append(cur); cur=[b]
if cur: lines.append(cur)
for l in lines:
    if len(l)<2: continue
    y=sum(p[1] for p in l)/len(l); G['ahropahgo-pass' if y>1190 and l[len(l)//2][0]>780 else 'canyon'].append(wall(l))
for r in floor.interiors:
    c=list(r.coords); y=Polygon(c).centroid.y; g='ahropahgo-pass' if y>1210 else 'canyon'
    k=max(1,len(c)//45); s=len(c)//k+1
    G[g].append(None); G[g].pop()
    if k==1: G[g].append(wall(c).replace('"/>',' Z"/>') if False else wall(c))
    else:
        for j in range(0,len(c)-1,s): G[g].append(wall(c[j:j+s+1]))
for c in [crag]+feet: G['crag-of-mea'].append(wall(c+[c[0]],'rm-s-wall_built'))
for k,g in ex.items(): G[k].append(el('floor-%d'%(4+list(ex).index(k)),'rm-f-floor_field','context',dpoly(g)))
# channel banks
S='''15897:844,616 841,626 844,636 844,652 848,658 858,658 868,661 875,669 875,682
12130:853,624 851,640 858,649 864,652 872,652 880,658 883,668 886,682
32c06:873,688 875,697 876,716 881,721 890,721 893,724 902,724 907,727 912,727
77bb2:881,688 881,695 884,700 884,710 889,715 894,716 901,716 905,718 912,718
cf4d4:918,714 923,715 931,716 938,712 944,715 952,716
9a359:918,723 934,724 942,725 952,724
89d12:972,777 969,788 973,796 973,806 975,812 970,819 970,825 973,832 970,842
0d9d5:981,781 980,800 983,811 980,824 980,842
0f91a:974,848 975,855 972,860 972,867 962,876 946,878 942,883 942,889 937,907 929,908 922,907 917,904 906,908
5521b:983,848 981,860 981,876 976,881 964,883 955,885 948,893 949,900 945,904 945,911 939,916 911,917
0abe6:876,938 873,948 877,958 874,969
07b32:884,944 884,957 885,969
8a633:887,976 887,983 884,990 886,996 894,1003 904,1003 912,1008 915,1018 917,1021 917,1028 920,1033 929,1036 939,1032 950,1036
1c8b3:878,976 878,982 876,988 877,1004 881,1009 888,1009 893,1012 900,1013 908,1021 908,1034 914,1041 920,1042 925,1044 936,1044 940,1046 950,1044'''
BR=[((875,682),(886,682),(881,688),(873,688)),((912,718),(912,727),(918,723),(918,714)),((970,842),(980,842),(983,848),(974,848)),((874,969),(885,969),(887,976),(878,976))]
for q,(p1,p2,p3,p4) in enumerate(BR):
    G['channel'].append(el(f'floor-{8+q}','rm-f-floor_field','floor-L1',dring([p1,p2,p3,p4])))
    for u,v in ((p1,p2),(p4,p3)): n[0]+=1; G['channel'].append(el(f'ledge-{n[0]}','rm-s-wall','walls',dline([u,v])))
    for u,v in ((p1,p4),(p2,p3)): n[0]+=1; G['channel'].append(el(f'wall-{n[0]}','rm-s-wall','walls-hidden',dline([u,v])))
for l in S.split('\n'):
    i,p=l.split(':'); i=next(t for t in T if t.endswith(i)); used.add(i)
    G['channel'].append(el(i.replace('wall-','ledge-'),'rm-s-wall','walls',dline([tuple(map(int,q.split(','))) for q in p.split()])))
G['canyon'].append(el('ledge-tbe5a5','rm-s-slope','slopes','M1000,787 L1003,782 L1007,778 L1012,775 L1017,773 L1022,772 L1027,773 L1032,775 L1037,778 L1041,782 L1044,787'))
# tunnels
a,b=twm
tw=[a,(660,687),(653,693),(641,698),(633,697),(630,690),(626,688),(620,691),(620,695),(626,701),(642,703),(654,699),(664,691),b]
G['tunnel-west']+= [el('floor-2','rm-f-paper','floor-L0',dpoly(Polygon(tw))),wall(tw,'rm-s-trail')]
a,b=tmm
l1=[a,(1385,589),(1394,581),(1406,577),(1413,578)]; r1=[b,(1390,591),(1397,586),(1407,583),(1413,583)]
G['tunnel-maze']+=[el('floor-3','rm-f-paper','floor-L0',dpoly(Polygon(l1+r1[::-1]))),wall(l1,'rm-s-trail'),wall(r1,'rm-s-trail')]
G['exit-maze-of-shakrami']=[el('floor-7','rm-f-paper','context',dring([(1413,578),(1417,578),(1423,569),(1428,566),(1429,558),(1427,552),(1421,544),(1428,544),(1433,547),(1435,560),(1433,573),(1428,575),(1424,583),(1419,584),(1413,583)]))]
names={'canyon':'Tahrongi Canyon','ahropahgo-pass':'Ahropahgo Pass','channel':'Dry Channel','crag-of-mea':'Crag of Mea','tunnel-west':'Western Tunnel','tunnel-maze':'Tunnel to the Maze of Shakrami','exit-meriphataud':'To Meriphataud Mountains','exit-sarutabaruta':'To East Sarutabaruta','exit-buburimu':'To Buburimu Peninsula','exit-maze-of-shakrami':'To Maze of Shakrami'}
head=open('drawing.svg').read().split('</svg>')[0]
open('out/drawing.svg','w').write(head+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in G.items())+'\n</svg>\n')
