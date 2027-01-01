import math,re
from shapely.geometry import Polygon,LineString
CX,CY=1013.5,882
def rot(p,k):
    a=math.radians(60*k);x,y=p[0]-CX,p[1]-CY
    return (math.floor(CX+x*math.cos(a)-y*math.sin(a)+.5),math.floor(CY+x*math.sin(a)+y*math.cos(a)+.5))
R=lambda ps,k:[rot(p,k) for p in ps]
def d(ps,close=False):
    return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in ps)+(' Z' if close else '')
out={}
def add(area,layer,cls,id,dd,extra=''):
    out.setdefault(area,[]).append(f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{dd}"{extra}/>')
W='rm-s-wall_built';F='rm-f-floor_built'
# master shapes: north pillar (k=0), east sector (k=0)
PIL=[(984,597),(990,707),(990,753),(995,760),(998,760),(1001,749),(1026,749),(1029,760),(1032,760),(1037,753),(1037,707),(1043,597)]
LIP=[(1177,815),(1188,859),(1188,905),(1177,949)]
GAP=[(1137,847),(1142,865),(1142,899),(1137,917),(1151,923),(1155,920),(1160,902),(1160,862),(1155,844),(1151,841)]
RIMA=[(1304,762),(1320,827),(1326,869)]; TUN=[(1392,869),(1392,895)]; RIMB=[(1326,895),(1320,937),(1304,1002)]
pn=['north','north-east','south-east','south','south-west','north-west']   # PIL turned k
# --- pillars
pil=[R(PIL,k) for k in range(6)]
for k in range(6):
    if k!=1: add('pillars','walls',W,'wall-pillar-'+pn[k],d(pil[k],True))
# north-east way: two straight sides
def yU(x): return 804-(x-1124)*150/260
def yL(x): return 826-(x-1137)*151/260
P=pil[1]
inn=LineString([P[0],P[-1]])
nU=(1123,805); nL=(1136,827)
out_e=[rot((984,573),1),rot((1043,573),1)]
def hit(l1,l2):
    q=LineString(l1).intersection(LineString(l2));return (round(q.x),round(q.y))
Uline=[(1100,yU(1100)),(1400,yU(1400))];Lline=[(1100,yL(1100)),(1400,yL(1400))]
iU,iL=hit([P[0],P[-1]],Uline),hit([P[0],P[-1]],Lline)
oU,oL=hit(out_e,Uline),hit(out_e,Lline)
add('pillars','walls',W,'wall-pillar-north-east-a',d([iU,P[0]]+P[1:5]+[nU]+[iU],True).replace(f' L{iU[0]},{iU[1]} Z',' Z'))
add('pillars','walls',W,'wall-pillar-north-east-b',d([nL]+P[7:]+[iL],True))
# --- lips
ids={0:'wall-tc6d76',2:'wall-t508d8',3:'wall-tcaf44',4:'wall-t00876',5:'wall-t7ce6e'}
lips=[R(LIP,k) for k in range(6)]
for k in range(6):
    if k!=1: add('arena','walls',W,ids[k],d(lips[k]))
l=lips[1]
add('arena','walls',W,'wall-tfe886',d([l[0],l[1],(1113,1027)]))
add('arena','walls',W,'wall-ta2363',d([(1093,1038),l[2],l[3]]))
# --- glowing gap
gn=['east','south-east','south-west','west','north-west','north-east']
gaps=[R(GAP,k) for k in range(6)]
gapl=[(gn[k],gaps[k]) for k in range(6) if k!=1]
g=gaps[1]
gapl+=[('south-east-a',[(1079,994),g[2],g[3],g[4],g[5],(1070,1019),(1082,1013)]),('south-east-b',[g[0],(1094,984),(1101,1002),(1117,986),g[9]])]
for n,p in gapl: add('arena','walls',W,'wall-gap-'+n,d(p,True))
# --- floors
ring=[]
for k in range(6):            # sector k clockwise: lip k, then pillar k+2 (south-east pillar follows east lip)
    ring+=lips[k]+[None]
hole=[];aren=[]
for k in range(6):
    p=pil[(k+2)%6]            # pillar after lip k; its points run from the side after to ...
    hole+=lips[k]+p[::-1][0:0]
# order by angle: lip k (clockwise) ends beside pillar k+2; PIL runs left->foot->right, seen from the centre clockwise
    hole+=[p[0],p[-1]]
    aren+=lips[k]+p[2:10]
outer=[]
for k in range(6):
    outer+=R(RIMA+(TUN if k!=1 else [])+RIMB,k)
add('stands','floor-L0',F,'floor-stands',d(outer,True)+' '+d(hole[::-1],True),' fill-rule="evenodd"')
add('arena','floor-L0',F,'floor-arena',d(aren,True)+' '+' '.join(d(p[::-1] if 1 else p,True) for n,p in gapl),' fill-rule="evenodd"')
# --- rim
SA=R(RIMA,1);SB=R(RIMB,1)
rim=[SB[0],SB[1],SB[2]]
seq=[]
for k in (2,3,4,5,0): seq+=R(RIMA+TUN+RIMB,k)
rim=SB+seq+SA
west=[(1194,1220),(1144,1306),(1158,1360),(1200,1384),(1209,1417),(1153,1515)]
east=[(1227,1220),(1171,1310),(1180,1343),(1222,1367),(1236,1421),(1175,1527)]
i=rim.index(rot(RIMA[0],0))
add('stands','walls',W,'wall-rim-a',d(rim[:i]+[oU]))
add('stands','walls',W,'wall-rim-b',d([oL]+rim[i:]))
add('stands','walls',W,'ledge-bar-outer',d([oU,oL]))
sch=[(1175,1527),(1190,1553),(1184,1560),(1174,1562),(1168,1567),(1174,1572),(1184,1574),(1190,1581),(1176,1605),(1151,1619),(1124,1619),(1121,1610),(1124,1601),(1120,1593),(1113,1597),(1106,1605),(1099,1605),(1085,1581),(1085,1553),(1099,1529),(1106,1529),(1113,1538),(1120,1541),(1124,1533),(1121,1524),(1124,1515),(1153,1515)]
add('south-way','floor-L0',F,'floor-south-way',d([SA[-1]]+east+sch[1:]+west[-2::-1]+[SB[0]],True))
add('south-way','walls',W,'wall-tbf825',d([SB[0]]+west))
add('south-way','walls',W,'wall-t0d647',d([SA[-1]]+east))
add('south-way','walls',W,'wall-south-chamber',d(sch))
a=(1379,round(yU(1379)));b=(1393,round(yL(1393)))
nch=[a,(1379,627),(1397,627),(1404,624),(1396,611),(1393,602),(1417,588),(1446,588),(1470,602),(1467,611),(1459,624),(1466,627),(1484,627),(1484,655),(1470,679),(1446,693),(1438,686),(1437,678),(1432,672),(1427,678),(1425,686),(1417,693),(1393,679),b]
nch=[p for i,p in enumerate(nch) if p!=nch[i-1]]
if abs(nch[-1][1]-nch[-2][1])<=2 and nch[-1][0]==nch[-2][0]: nch.pop(-2)
add('north-east-way','floor-L0',F,'floor-north-east-way',d([nU]+nch+[nL,(1133,828),(1120,807)],True))
add('north-east-way','walls',W,'wall-t83885',d([oU,a]))
add('north-east-way','walls',W,'wall-ta202b',d([oL,b]))
add('north-east-way','walls',W,'wall-north-east-chamber',d(nch))
add('north-east-way','walls-hidden',W,'wall-t83885-under',d([iU,oU]))
add('north-east-way','walls-hidden',W,'wall-ta202b-under',d([iL,oL]))
add('stands','floor-L1',F,'floor-ledge-bar',d([iU,oU,oL,iL],True))
add('stands','walls',W,'ledge-bar-inner',d([iU,iL]))
names={'arena':'Arena','pillars':'Pillars','stands':'Stands and ledge','south-way':'South way','north-east-way':'North-east way'}
import itertools
cnt={'wall':itertools.count(1),'floor':itertools.count(1),'ledge':itertools.count(1)}
def ren(m):
    i=m.group(1)
    if re.fullmatch(r'wall-t[0-9a-f]{5}',i): return m.group(0)
    if i.endswith('-under'): return f'id="{i[:-6]}.1"'
    k=i.split('-')[0]; n=f'{k}-{next(cnt[k])}'; print(n,'=',i); return f'id="{n}"'
for ar in ('stands','arena','south-way','north-east-way','pillars'): out[ar]=[re.sub(r'(?<= )id="([^"]+)"',ren,x) for x in out[ar]]
s=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
for ar in ('stands','arena','south-way','north-east-way','pillars'):
    s+=f'<g id="{ar}" data-name="{names[ar]}">\n'+'\n'.join(out[ar])+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
for n,p in (('arena',aren),('hole',hole),('outer',outer),('NEpA',[iU]+P[:5]+[nU])): print(n,Polygon(p).is_valid)
print(iU,iL,oU,oL,rim[:3],rim[-3:])
