import sys;sys.path[:0]=['.','scratch']
from newmask import *
from shapely.ops import unary_union
T=shapes('out/drawing.svg','floor-(30[1-9]|3[1-9]|4)');pl=dict(shapes('out/drawing.svg','floor-200'))['floor-200']
import re as r_
print('off the quarter grid',[i for i,p in T if any(abs(v*4-round(v*4))>1e-6 for v in np.ravel(p.exterior.coords))],'pieces',len(T))
for i,p in T:
    a=p.intersection(pl).area;d=p.distance(pl)
    if d<.2:print(i,'ground: gap %.2f overlap %.2f'%(d,a),[round(v,1) for v in p.buffer(.15).intersection(pl.buffer(.15)).bounds])
mn=min((a.distance(b),i,j) for i,a in T for j,b in T if i<j);print('nearest ledges',mn)
hit=lambda x,y:[i for i,p in T if p.distance(shapely.Point(x,y))<.45]
for n,L in dict(ground_up1=[(1370.6,1096.5),(1370,1091),(1369,1086),(1367,1081.2),(1366,1078)],ground_up2=[(1366.6,1107.6),(1365.5,1109),(1368.6,1117),(1361,1128.6),(1354.2,1130.7),(1352.2,1133.5),(1351.8,1137),(1353.2,1141),(1360,1142.8),(1369.5,1152)],up=[(1365.8,1107.4),(1368.5,1103.8),(1369.3,1100.5),(1366.3,1104),(1364,1109),(1365.8,1120),(1360,1127),(1352.8,1130.3),(1351,1134),(1351.2,1140),(1355.8,1143.5),(1358.5,1148.5),(1359,1152),(1357,1156)]).items():print(n,[hit(*q) for q in L])
