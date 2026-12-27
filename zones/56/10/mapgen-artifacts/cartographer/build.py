import sys; sys.path.insert(0,'.')
import numpy as np, measure as M, shapely, math
from shapely import Polygon, box, LineString
from shapely.ops import linemerge
from scipy import ndimage as nd
TOL=float(sys.argv[1]) if len(sys.argv)>1 else 2.2
U0,V0,U1,V1=720,850,1420,1484
f,k,o=M.heights('ground',U0,V0,U1,V1)
H,W=f.shape
uu,vv=np.meshgrid(o[0]+(np.arange(W)+.5)/k,o[1]+(np.arange(H)+.5)/k)
def disk(r):
    n=int(r*k); y,x=np.mgrid[-n:n+1,-n:n+1]; return x*x+y*y<=(r*k)**2+.1
def opn(m,r): return nd.binary_opening(m,disk(r))
def cls(m,r): return nd.binary_closing(np.pad(m,20),disk(r))[20:-20,20:-20]
def inside(*pts): return shapely.contains_xy(Polygon(pts),uu,vv)
def bx(a,b,c,d): return (uu>a)&(uu<c)&(vv>b)&(vv<d)
def keep(m,area):
    l,n=nd.label(m); a=nd.sum(m,l,range(n+1))[path]; return (a>=area)[l]&m
G=cls(np.isfinite(f),1.0)
G=~keep(~G,23)|G                       # holes under 9 yalm2 are floor
# doorways: straight bands over the flared gates
for b in [(768,922,777,934),(768,1114,777,1126),(884,1114,908,1126),(897,1306,908,1318),(987,897,998,912),(985,1280,998,1292),(921,1140,935,1152),(1010,987,1030,998),(1178,897,1190,906)]: G|=bx(*b)
G&=~(bx(740,900,768,945)|bx(740,1100,768,1140)|bx(860,1296,896,1326)|bx(980,850,1010,896)|bx(1170,850,1200,896))
G&=~(bx(830,1218,843,1240)|bx(878,1150,895,1164))
for j in [(998.5,1279,1009,1291),(974,1280,985,1291),(911,1139,921,1152),(935.5,1139,943,1152),(1012,978,1026,986.5),(1012,998.5,1026,1008)]: G&=~bx(*j)
seab=(uu>860)&bx(840,850,1420,1484)
G=opn(G,2.2)|(G&bx(960,1284,1080,1300)&False)
h=np.where(np.isfinite(f),f,-9)
beachbox=bx(838,1152,1152,1276)|bx(1030,894,1152,1276)|bx(1084,1086,1420,1484)|bx(1130,1200,1420,1484)
caveE=inside((1146,850),(1146,1091),(1420,1091),(1420,850))
beachbox&=~caveE
# rock that stands on the beach, solid
rocks=[[(1056,1190),(1064,1187),(1073,1191),(1075,1200),(1066,1207),(1057,1207),(1054,1200)],
       [(1100,1113),(1107,1109),(1114,1112),(1115,1118),(1110,1124),(1103,1123)],
       [(867,1232),(871,1225),(880,1224),(888,1231),(887,1240),(880,1244),(871,1242)]]
R=np.zeros_like(G)
for r in rocks: R|=inside(*r)
land=G&(~beachbox|(h>=0.2)|R)
# notfloor over the water
for why,m in M.not_floor('ground',f,k,o): land&=~(nd.binary_dilation(m,disk(1.5))&beachbox&(uu>1096))
land&=~(inside((1136,1230),(1146,1230),(1156,1252),(1147,1256)))
land&=~bx(1112,1205,1146,1231)
land=np.where(beachbox,opn(land,1.8)|R,land)&G
land=np.where(beachbox,cls(land,1.0),land)&G
land=keep(land,60)
land=~keep(~land,23)|land
water=G&~land
# banks
bankbox={'bank-south-west':bx(896,1150,962,1226),'bank-south':bx(958,1204,1026,1276),'bank-north':bx(1028,960,1099,1022),'bank-east':bx(1078,1024,1146,1090)}
bank=np.zeros_like(G); lab=np.zeros(G.shape,int)
names=['outside','water','beach','rock']
lab[water]=1; lab[land]=2
for n,b in bankbox.items():
    m=keep(opn(land&(h>12.4)&nd.binary_dilation(b,disk(8))&~R,2.0)&b,400); m=~keep(~m,60)|m
    names.append(n); lab[m&land]=len(names)-1; print(n,m.sum()[path])
lab[R&land]=3
caves={'caves-west':land&~beachbox&(uu<1030)&(vv<1152),'caves-south':land&(vv>1270)&(uu<1086)&~beachbox,'cave-east':land&caveE}
for n,m in caves.items():
    names.append(n); lab[m]=len(names)-1
left=(lab==2)&~beachbox; print('left over',left.sum(), [ (uu[left].min(),vv[left].min(),uu[left].max(),vv[left].max()) if left.any() else 0])
# islands
l,n=nd.label(lab==2)
main={l[int((v-o[1])*k),int((u-o[0])*k)] for u,v in((990,1175),(1050,1100),(1060,1240),(1120,970),(1200,1120),(1125,900),(1350,1120),(1120,1440))}
ext={'context-east':(lab==2)&(uu>1364)&(vv<1200),'context-south':(lab==2)&(vv>1430)&(uu<1160)}
names.append('islands'); isl=(lab==2)&~np.isin(l,list(main)); lab[isl]=len(names)-1
for i in range(1,n+1):
    if i not in main: s=nd.find_objects(l)[i-1]; print('isl',o[0]+s[1].start/k,o[1]+s[0].start/k,(l==i).sum()[path])
m=opn(lab==len(names)-1,3.5); l3=cls(m,4.0); lab[lab==len(names)-1]=1; lab[l3&((lab==1))]=len(names)-1
lab[~G]=np.where(lab[~G]==len(names)-1,len(names)-1,0)
for n_,m in ext.items(): names.append(n_); lab[m]=len(names)-1
# pillars are cut out afterwards, finer
hol=nd.binary_fill_holes(land)&~land&~water&~G
hol&=~beachbox
l2,n2=nd.label(hol); pillars=[]
for i,sl in enumerate(nd.find_objects(l2)):
    m=l2==i+1; a=m.sum()[path]
    if a<420:
        g=M.mask_polygon(m,k,o)
        if hasattr(g,'geoms'): g=max(g.geoms,key=lambda q:q.area)
        pillars.append(g.simplify(1.0)); lab[m]=-1
# crumbs and filled pillars take the label beside them
bad=lab==-1
for i in range(1,len(names)):
    if names[i] in('islands','rock'): continue
    big=keep(lab==i,45); bad|=(lab==i)&~big
ix=nd.distance_transform_edt(bad,return_distances=False,return_indices=True)
lab=lab[ix[0],ix[1]]
print('pillars',len(pillars))
polys=[];ids=[]
for i,nme in enumerate(names):
    if nme=='outside': continue
    g=M.mask_polygon(lab==i,k,o)
    if g.is_empty: continue
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        polys.append(p);ids.append(nme)
import pickle
S=shapely.coverage_simplify(np.array(polys,dtype=object),TOL)
pickle.dump((list(S),ids,pillars),open('scratch/cov.pkl','wb'))
print(len(S),sum(shapely.get_num_coordinates(S)))
