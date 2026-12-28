import json,math,re,subprocess
from PIL import Image
import numpy as np
# --- roads: waypoints read off the texture, snapped to the brown band
im=np.asarray(Image.open('views/texture.field-700-560-1160-1400-x2.png').convert('RGB')).astype(float)
br=im[:,:,0]-im[:,:,1]      # brown over green
import itertools
k=3
def val(x,y):
    i=int(round((x-700)*2));j=int(round((y-560)*2))
    return br[max(0,j-k):j+k+1,max(0,i-k):i+k+1].mean()
R=[[(785,591),(808,592),(822,620),(844,628),(848,650),(848,690),(850,719)],
[(850,719),(880,720),(960,722),(974,716),(980,695),(1006,685),(1030,688),(1071,687)],
[(850,719),(822,724),(816,752),(817,780),(814,816),(822,842),(835,847),(872,848),(882,872),(890,878),(940,879),(996,878),(1007,866),(1009,826),(1018,818),(1034,812),(1042,792),(1060,784),(1080,783),(1102,784)],
[(816,752),(785,751)],
[(722,975),(742,974),(775,976),(784,990),(785,1020),(793,1036),(812,1042),(815,1070),(822,1100),(845,1107),(850,1125),(862,1135),(905,1137),(912,1150),(913,1168)],
[(913,1168),(965,1168),(975,1182),(976,1220),(986,1230),(1000,1232),(1050,1233),(1085,1232),(1102,1226),(1108,1206),(1118,1200),(1134,1200)],
[(913,1168),(910,1190),(890,1200),(881,1215),(880,1280),(875,1292),(855,1300),(848,1315),(849,1345),(842,1355),(822,1363),(816,1372),(815,1389)]]
def snap(p):
    x,y=p;b=max(((val(x+a,y+c)-0.25*math.hypot(a,c),a,c) for a in range(-5,6) for c in range(-5,6)))
    return (x+b[1],y+b[2])
lines=[]
fixed={(850,719):None,(816,752):None,(913,1168):None}
for f in fixed: fixed[f]=snap(f)
for r in R: lines.append([fixed.get(p) or snap(p) for p in r])
def smooth(l):
    for _ in range(2):
        o=[l[0]]
        for a,b in zip(l,l[1:]):
            o+= [(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        o.append(l[-1]);l=o
    # drop near-duplicates
    q=[l[0]]
    for p in l[1:]:
        if math.dist(p,q[-1])>=7: q.append(p)
    if q[-1]!=l[-1]: q[-1]=l[-1]
    return q
W=3.5   # half width
def band(l):
    L=[];Rr=[]
    for i,p in enumerate(l):
        a=l[max(0,i-1)];b=l[min(len(l)-1,i+1)]
        d=math.dist(a,b);nx,ny=-(b[1]-a[1])/d*W,(b[0]-a[0])/d*W
        L.append((p[0]+nx,p[1]+ny));Rr.append((p[0]-nx,p[1]-ny))
    pts=L+Rr[::-1]
    return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in pts)+' Z'
sm=[smooth(l) for l in lines]
road=' '.join(band(l) for l in sm)
# --- trees (trunk foot from the game map), scale, mirrored
T=[(814,713,1,0),(879,699,1.05,1),(923,682,1,0),(958,704,.95,1),(780,732,.9,0),(998,738,.9,0),
(851,836,.95,1),(904,851,1,0),(978,858,.95,0),(1064,840,.9,1),(940,869,.95,0),(1044,880,.95,0),
(812,900,.9,0),(853,922,1.05,1),(886,943,.9,0),(922,948,1.05,0),(1023,926,1.1,1),(994,956,.95,0),(1060,960,1.05,0),(1028,975,.9,1),
(812,1028,.9,1),(842,1051,1.1,0),(784,1087,.9,0),(864,1112,.9,1),
(1023,1173,.95,0),(1005,1212,.9,1),(931,1229,.95,0),(906,1255,.9,1),(951,1259,.9,0),
(1101,1300,.9,0),(1080,1340,.9,1),(1147,1343,1.1,0),(1110,1374,.9,1),(1178,1368,.95,1),(1134,1404,.9,0),
(1043,1375,.95,0),(1057,1420,.9,1),(878,1358,.95,0),(885,1399,.9,1)]
# lines of the drawing
seg=[]
for m in re.finditer(r'<path[^>]*data-layer="(walls|slopes)"[^>]* d="([^"]+)"',open('drawing.svg').read()):
    for sp in re.split('(?=M)',m[2]):
        P=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sp)]
        if 'Z' in sp: P.append(P[0])
        seg+=[(a,b,m[1]) for a,b in zip(P,P[1:])]
seg+=[(a,b,'road') for l in sm for a,b in zip(l,l[1:])]
def inbox(s,b):
    (x0,y0),(x1,y1),_=s
    return any(b[0]<x0+(x1-x0)*t/20<b[2] and b[1]<y0+(y1-y0)*t/20<b[3] for t in range(21))
out=[]
for x,y,s,mi in sorted(T,key=lambda t:t[1]):
    w,h,ax,ay=44*s,52*s,22*s,50*s
    b=(x-ax+3,y-ay+3,x+ax-3,y-ay*.4)
    hit={s[2] for s in seg if inbox(s,b)}|{s[2] for s in seg if inbox(s,(x-3,y-ay*.4,x+3,y+1))}
    if hit: print('hit',x,y,hit)
    for X,Y,_,_ in T:
        if (X,Y)<(x,y) and math.hypot(X-x,Y-y)<30: print('close',x,y,X,Y)
    f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    t=' transform="translate(%d 0) scale(-1 1)"'%(2*x) if mi else ''
    out.append(((x,y),'<use href="#rm-tree" data-layer="decorations" x="%s" y="%s" width="%s" height="%s"%s/>'%(f(x-ax),f(y-ay),f(w),f(h),t)))
pond="M906,1328 L908,1328 L909,1330 L909,1333 L910,1335 L910,1336 L912,1337 L914,1337 L918,1336 L923,1335 L927,1334 L929,1334 L931,1335 L934,1336 L936,1338 L937,1340 L938,1342 L938,1345 L937,1348 L936,1350 L936,1354 L936,1357 L936,1361 L935,1364 L934,1367 L936,1368 L937,1369 L939,1370 L942,1370 L948,1368 L952,1368 L954,1366 L958,1366 L961,1366 L965,1366 L968,1368 L972,1369 L975,1370 L979,1370 L983,1370 L986,1368 L988,1367 L991,1366 L994,1366 L997,1366 L1000,1364 L1003,1364 L1006,1366 L1009,1367 L1011,1368 L1013,1369 L1016,1369 L1017,1368 L1018,1367 L1017,1365 L1015,1362 L1013,1360 L1012,1360 L1011,1358 L1010,1354 L1009,1352 L1008,1352 L1005,1351 L1000,1351 L997,1352 L994,1353 L992,1354 L989,1353 L986,1352 L984,1351 L980,1350 L978,1349 L974,1350 L968,1351 L965,1352 L963,1354 L961,1354 L959,1354 L957,1353 L954,1352 L952,1350 L951,1347 L950,1345 L950,1343 L951,1341 L952,1338 L952,1336 L952,1332 L952,1329 L953,1324 L954,1321 L952,1320 L951,1319 L949,1318 L946,1318 L943,1318 L939,1319 L934,1321 L930,1322 L926,1322 L923,1322 L920,1324 L917,1323 L914,1322 L910,1320 L908,1319 L905,1318 L904,1319 L903,1320 L902,1321 L903,1323 L904,1326 Z"
G={'ronfaure':['<path id="road-ronfaure" data-layer="decorations" class="rm-f-road" fill-rule="nonzero" d="%s"/>'%road,
 '<path id="water-knightwell" data-layer="water" class="rm-f-pond" d="%s"/>'%pond,
 '<path id="edge-knightwell" data-layer="water" class="rm-s-water_edge" d="%s"/>'%pond]+[o for _,o in out],
'towers':['<path id="tower-west" data-layer="landmarks" class="rm-f-ink_deco" d="M746,763 L756,763 L756,774 L746,774 Z"/>',
 '<path id="tower-east" data-layer="landmarks" class="rm-f-ink_deco" d="M1195,1387 L1206,1387 L1206,1398 L1195,1398 Z"/>'],
'outpost':['<path id="outpost-house" data-layer="landmarks" class="rm-f-paper" d="M877,1164 L883,1164 L883,1173 L877,1173 Z"/>'],
'city-wall':['<path id="city-east-inner" data-layer="landmarks" class="rm-s-building" data-unreached="1" d="M1294,796 L1348,742 L1348,620"/>',
 '<path id="city-east-outer" data-layer="landmarks" class="rm-s-building" data-unreached="1" d="M1300,800 L1356,744 L1356,620"/>']}
s=open('decor.svg').read()
s=re.sub(r'(<g id="[^"]+" data-name="[^"]*">\n).*?(?=</g>)',lambda m:m[1],s,flags=re.S)
for g,L in G.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+'\n'.join(L)+'\n',s);assert n==1
open('out/decor.svg','w').write(s)
