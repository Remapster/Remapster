import re
F='out/drawing.svg'
s=open('drawing.svg').read()          # always from the placed copy
P=lambda t:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',t)]
D=lambda pts,z=False:'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if z else '')
def get(i): return re.search(r'<path id="%s"[^>]* d="([^"]+)"/>'%i,s).group(1)
def setd(i,d,extra=''):
    global s
    s=re.sub(r'(<path id="%s"[^>]* d=")[^"]+("/>)'%i,lambda m:m.group(1)+d+m.group(2)+extra,s)
def rmv(i):
    global s
    n=len(s); s=re.sub(r'<path id="%s"[^>]*/>\n?'%i,'',s); assert len(s)<n
def path(i,layer,cls,d,x=''): return '\n<path id="%s" data-layer="%s" class="%s"%s d="%s"/>'%(i,layer,cls,x,d)
def splice(L,new,lo,hi):
    """new[0], new[-1] are kept points of L; everything between goes"""
    a,b=L.index(lo),L.index(hi)
    if a>b: a,b=b,a; new=new[::-1]
    return L[:a]+new+L[b+1:]
wn=[90]; ln=[16]
def wid(): wn[0]+=1; return 'wall-%d'%wn[0]
def lid(): ln[0]+=1; return 'ledge-%d'%ln[0]

tb=P(get('wall-tb4d38')); a7=P(get('wall-t7f15c')); t5=P(get('wall-t522b8')); t8=P(get('wall-t8e0a2'))
fl=get('floor-1'); rings=[P(r) for r in fl.split('Z') if r.strip()]; R=rings[0]
# ways to Fort Karugo-Narugo
c7n=P('442,823 441,833 435,840 428,843 424,851 404,854 397,854 387,853 379,849')
c7s=P('370,849 372,856 377,867 384,876 397,873 404,872 421,871 424,861 435,857 436,850 443,846 452,841')
c8n=P('445,985 441,979 435,977 434,966 424,963 422,956 418,948 404,951 398,951 385,951 379,957 372,959 370,976')
c8s=P('377,976 379,972 386,972 398,969 404,968 418,968 425,973 430,981 435,984 440,991')
cbn=P('473,1315 467,1320 464,1326 456,1326 452,1333 436,1335 429,1336 425,1335 412,1338 404,1342 403,1351 401,1360')
cbs=P('408,1360 410,1356 429,1354 436,1352 450,1352 455,1349 459,1342 462,1335 472,1329 479,1324')
l4=P('1512,521 1515,519 1524,509 1535,500 1551,505 1564,505 1560,518 1549,520 1532,522 1520,527 1518,537 1516,545')
def seg(L,a,b): return L[L.index(a):L.index(b)+1]
w1=seg(tb,tb[0],(442,823))[:-1]+c7n
w2=c7s[:-1]+seg(tb,(452,841),(547,871))
w3=[(553,867)]+seg(tb,(556,865),(541,953))
w4=[(535,956)]+seg(tb,(532,958),(445,985))[:-1]+c8n
w5=c8s[:-1]+seg(tb,(440,991),(473,1315))[:-1]+cbn
w6=cbs[:-1]+seg(tb,(479,1324),(763,1479))
cls=('walls','rm-s-wall')
setd('wall-tb4d38',D(w1),''.join('\n'.join(['',path(wid(),*cls,D(w)).strip()]) for w in (w2,w3,w4,w5,w6)))
setd('wall-t522b8',D(seg(t5,(764,1456),(1368,1441))),path(wid(),*cls,D([(1375,1447)]+seg(t5,(1389,1450),t5[-1])+[(1486,1060)])))
setd('wall-t8e0a2',D([(1486,1052)]+t8[:t8.index((1516,545))+1]))
setd('wall-t7f15c',D(l4[::-1]+a7[a7.index((1507,536)):]))
# floor
R=splice(R,c7n+c7s,(442,823),(452,841))
R=splice(R,c8n+c8s,(445,985),(440,991))
R=splice(R,cbn+cbs,(473,1315),(479,1324))
R=splice(R,P('547,871 553,867 556,865'),(547,871),(556,865))
R=splice(R,P('541,953 535,956 532,958'),(541,953),(532,958))
R=splice(R,P('1371,1446 1375,1447 1389,1450'),(1371,1446),(1389,1450))
R=splice(R,P('764,1456 763,1479'),(764,1456),(763,1479))
R=splice(R,l4,(1512,521),(1516,545))
R=splice(R,P('1478,1049 1484,1051 1486,1051'),(1478,1049),(1486,1051))
rings[0]=R; setd('floor-1',' '.join(D(r,True) for r in rings))
# gates
B=('walls','rm-s-wall_built')
gates=[('536,547 540,547'),('548,547 556,547'),('764,1456 763,1479')]
gx=''.join(path(wid(),*B,D(P(g))) for g in gates)
s=s.replace('\n</g>\n<g id="galesmouth"',gx+'\n</g>\n<g id="galesmouth"')
fort='<g id="fort-karugo-narugo" data-name="Fort Karugo-Narugo [S]">'
for i,d in enumerate(['379,849 376,843 366,834 352,818 344,824 356,838 365,845 370,849',
  '370,976 366,982 352,991 336,1000 343,1008 358,999 373,987 377,976',
  '401,1360 397,1364 388,1369 374,1379 380,1388 392,1379 404,1369 408,1360']):
    fort+=path('floor-%d'%(6+i),'context','rm-f-floor_field',D(P(d),True))
k='1325,1506 1294,1529 1293,1537 1300,1537 1301,1530 1309,1523 1321,1521 1329,1515 1331,1506'
k='1325,1506 1322,1513 1315,1517 1303,1519 1294,1529 1293,1537 1300,1537 1301,1530 1308,1524 1321,1521 1330,1513 1331,1506'
fort+=path('floor-9','context','rm-f-paper',D(P(k),True),' data-covered="yes"')
for g in ['397,854 397,860','397,868 397,873','398,951 398,956','398,964 398,969','429,1336 429,1340','429,1348 429,1354']:
    fort+=path(wid(),*B,D(P(g)))
fort+='\n</g>\n'
# caves
def cave(n,W,E):
    W,E=P(W),P(E)
    return path('floor-%d'%n,'floor-L0','rm-f-paper',D(W+E[::-1],True))+path(wid(),'walls','rm-s-trail',D(W))+path(wid(),'walls','rm-s-trail',D(E))
cv='<g id="caves" data-name="Caves">'
cv+=cave(10,'547,871 550,879 558,889 557,899 549,902 547,909 538,910 534,913 532,916 528,917 526,921 525,936 531,945 535,956',
            '553,867 557,878 564,888 562,903 559,908 556,909 553,912 549,914 541,915 539,923 531,925 531,935 538,945 541,953')
cv+=cave(11,'1368,1441 1367,1449 1357,1463 1358,1475 1350,1477 1348,1484 1338,1486 1333,1490 1327,1494 1325,1500 1325,1506',
            '1375,1447 1371,1454 1363,1465 1364,1477 1360,1482 1356,1487 1352,1490 1341,1491 1339,1499 1332,1501 1331,1506')
cv=cv.replace('M1368,1441 L1367,1449','M1371,1446 L1368,1441 L1367,1449',1)
cv+='\n</g>\n'
# ramps
def tr(c,f): return lambda q:(c[0]+f(*q)[0],c[1]+f(*q)[1])
RA=[('ledge-t27b09',(1141,1013),lambda u,d:(-u,d),1),('ledge-ta4f26',(1205,1259),lambda u,d:(-u,-d),0),
 ('ledge-t329c1',(891,1107),lambda u,d:(-u,d),1),('ledge-t6dbfd',(921,1013),lambda u,d:(-u,d),1),
 ('ledge-te4fd1',(963,1163),lambda u,d:(-u,-d),0),('ledge-ta64da',(1005,1091),lambda u,d:(-d,-u),0),
 ('ledge-ta4f26',(1227,1141),lambda u,d:(-d,-u),0),('ledge-t89144',(796,1230),lambda u,d:(u,-d),0)]
led={}
def hit(L,g,horizontal):
    """whole-px point of polyline L at coordinate g (x if horizontal) nearest guess"""
    best=None
    x,y=g
    for i,(p,q) in enumerate(zip(L,L[1:])):
        a,b=(p[0],q[0]) if horizontal else (p[1],q[1]); v=x if horizontal else y
        if a!=b and min(a,b)<=v<=max(a,b):
            t=(v-a)/(b-a); o=(round(p[0]+t*(q[0]-p[0])),round(p[1]+t*(q[1]-p[1])))
            dd=abs(o[0]-x)+abs(o[1]-y)
            if best is None or dd<best[0]: best=(dd,i,o)
    assert best and best[0]<14,(g,best); return best[1],best[2]
rx=''
for n,(l,c,f,join) in enumerate(RA):
    T=tr(c,f); hz=n not in(5,6)
    parts=led.setdefault(l,[P(get(l))])
    for k,L in enumerate(parts):
        try: i1,p1=hit(L,T((-3,-7)),hz); i2,p2=hit(L,T((3,-7)),hz); break
        except AssertionError: pass
    else: raise SystemExit('no ledge '+l)
    if i1<i2 or (i1==i2 and (abs(p1[0]-L[i1][0])+abs(p1[1]-L[i1][1])<abs(p2[0]-L[i1][0])+abs(p2[1]-L[i1][1]))): lo,hi=(i1,p1),(i2,p2)
    else: lo,hi=(i2,p2),(i1,p1)
    first=[q for q in L[:lo[0]+1] if q!=lo[1]]+[lo[1]]; rest=[hi[1]]+[q for q in L[hi[0]+1:] if q!=hi[1]]
    if join:
        far=T((16,-7))
        for W in (first,rest):
            try: ii,pf=hit(W,far,hz)
            except AssertionError: continue
            if pf not in W: W.insert(ii+1,pf)
            break
        C=[(6,9),(13,9),(16,7)]; Ce=[pf]
    else:
        C=[(6,9),(13,9),(16,7),(16,-1),(14,-3),(3,-3)]; Ce=[p2]
    parts[k:k+1]=[first,rest]
    rx+=path(wid(),*B,D([p1]+[T(q) for q in[(-3,12),(-1,15),(8,15)]]))
    rx+=path(wid(),*B,D([T(q) for q in C]+Ce))
for l,parts in led.items():
    setd(l,D(parts[0]),''.join(path(lid(),*cls,D(p)) for p in parts[1:]))
ramps='<g id="cliff-ramps" data-name="Yagudo cliff ramps">'+rx+'\n</g>\n'
for g in('tahrongi-canyon','zitah'): s=re.sub(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S)
s=s.replace('</svg>',fort+cv+ramps+'</svg>')
setd('wall-90','M658,674 L662,672 L672,679 L672,682 L662,688 L658,686 Z')
open(F,'w').write(s)
import shapely.geometry as G
for r in rings[:1]: print('floor valid',G.Polygon(R).is_valid)
