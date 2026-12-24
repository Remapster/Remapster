import json,sys,math
sys.path.insert(0,'scratch')
from tl import traced
from shapely.geometry import *
from shapely.ops import unary_union,linemerge,snap
from shapely import set_precision
T=traced()
F=json.load(open('walkable.geojson'))['features']
P={}
for f in F:
  g=shape(f['geometry']).buffer(0); k=f['properties']['piece']; P[k]=P[k].union(g) if k in P else g
B=box
def polys(g): return [p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>1]
def lines(g):
  if g.is_empty: return []
  if g.geom_type in('MultiLineString','GeometryCollection'):
    ls=[x for x in g.geoms if x.geom_type=='LineString']; 
    if not ls: return []
    m=linemerge(ls) if len(ls)>1 else ls[0]
    return list(getattr(m,'geoms',[m]))
  return [g] if g.geom_type=='LineString' else []
def fill(g,amin=0,where=None):
  o=[]
  for p in polys(g):
    o.append(Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>=amin and not(where is not None and where.contains(Polygon(r).representative_point()))]))
  return unary_union(o)
def smooth(g,r=3.5): return g.buffer(r).buffer(-2*r).buffer(r)
def simp(g,t=1.6): return set_precision(g.simplify(t),1.0)
big=lambda g:max(polys(g),key=lambda p:p.area)
# --- hand shapes
creekW=Polygon([(819,939),(826,938),(836,940),(848,936),(860,939),(877,941),(902,940),(909,943),(918,938),(927,940),(936,936),(940,929),(941,920),(951,908),(964,906),(974,903),(973,914),(957,917),(950,924),(948,935),(940,945),(924,948),(912,953),(900,949),(880,953),(870,949),(858,948),(851,945),(842,950),(826,949),(819,951)])
creekE=Polygon([(980,903),(990,906),(998,904),(1003,898),(1004,889),(1012,879),(1020,876),(1030,876),(1037,879),(1046,874),(1062,876),(1069,879),(1069,882),(1050,885),(1043,889),(1028,885),(1016,888),(1013,903),(1002,914),(986,916),(980,913)])
ob1=Polygon([(1225,1041),(1224,1052),(1227,1072),(1225,1091),(1222,1101),(1237,1101),(1239,1086),(1242,1073),(1240,1061),(1238,1040)])
ob2=Polygon([(1223,1107),(1224,1127),(1231,1138),(1244,1143),(1253,1144),(1257,1149),(1257,1156),(1254,1165),(1269,1165),(1272,1156),(1272,1144),(1266,1134),(1256,1130),(1244,1129),(1240,1125),(1238,1107)])
ob3=Polygon([(1255,1171),(1257,1181),(1256,1191),(1261,1197),(1266,1196),(1272,1189),(1271,1171)])
CREEKS=[creekW,creekE,ob1,ob2,ob3]
zeg=Polygon([(1030,925),(1060,850),(1130,740),(1215,705),(1300,745),(1375,790),(1350,865),(1346,880),(1346,912),(1410,950),(1345,995),(1262,1045),(1195,1080),(1090,1050),(1060,980)])
south=B(868,1122,960,1207).difference(B(868,1185,892,1207))
E0=unary_union([P[0],P[4],P[5],P[7],P[15],P[16]])
E0=E0.union(B(818,896,850,915)&P[7].buffer(8)&E0.buffer(4))
E0=fill(E0.buffer(3).buffer(-3).union(unary_union(CREEKS).buffer(3)&B(822,860,1300,1192)),60*.64,unary_union([zeg,south]))
E0=E0.union(zeg&B(1040,720,1344,1075)&E0.buffer(9)) if False else E0
hallc=E0
# exit cuts
CUT={'palb':B(1384,340,1430,385),'old1':B(1352,700,1385,731),'old2':B(1447,735,1480,763),'bast':B(1500,1065,1530,1100),'sge':B(900,1375,1070,1560),'sgw':B(560,1533,700,1700),'kon':B(560,740,640,838)}
tun=unary_union(list(CUT.values()))
E=big(smooth(E0.difference(tun)))
E=fill(E,60*.64,unary_union([zeg,south])); E=big(simp(E))
CR=unary_union(CREEKS)
GB=B(445,930,812,1062)
BR=Polygon([(717,955),(725,955),(728,993),(719,993)])
W0S=unary_union([P[1]]+[P[k] for k in(6,8,11,14)]); W0S=W0S.buffer(3).buffer(-3).union(W0S.buffer(8).buffer(-8)&GB)
W0N=unary_union([P[2].difference(BR)]+[P[k] for k in(9,10,12,13)]); W0N=big(W0N.buffer(3).buffer(-3).union(W0N.buffer(8).buffer(-8)&GB).difference(BR.intersection(B(700,961,740,1000))))
out=P[1]
def west(g,band):
  g=g.difference(tun)
  z=unary_union([g,E]).buffer(9,).buffer(-9).difference(E)&band
  g=smooth(g.union(z.buffer(.5))).difference(E)
  g=big(g)
  g=fill(g,60*.64); g=simp(g)
  return big(set_precision(g.difference(E),1.0))
WS=west(W0S,Polygon([(800,953),(830,953),(840,1000),(830,1100),(800,1195),(735,1195),(735,1160),(780,1090),(770,1040),(780,990)]))
WN=west(W0N,Polygon([(795,885),(830,885),(832,936),(812,930),(800,925)]))
E=big(set_precision(E,1.0))
gw=Polygon([tuple(map(float,p.split(','))) for p in json.load(open('scratch/gw.json'))['pieces'][1]['d'].replace('M','').replace('Z','').replace('L','').split()]) 
g3=P[3]
mainbank=g3.difference(B(817,890,870,960)).difference(B(425,1000,442,1030)).difference(B(425,1045,442,1080))
json.dump(None,open('scratch/x.json','w'))
if __name__=='__main__':
  for n,g in dict(E=E,WS=WS,WN=WN).items(): print(n,g.geom_type,round(g.area),len(g.exterior.coords),[( [round(x) for x in r.bounds],round(Polygon(r).area)) for r in g.interiors])
  print('gw',gw.is_valid,gw.bounds,[ (round(p.area),p.bounds) for p in polys(mainbank)])
  from PIL import Image,ImageDraw
  im=Image.new('RGB',(1300,1300),(240,230,200));d=ImageDraw.Draw(im)
  t=lambda c:[(x-400,y-360) for x,y in c]
  for g,c in((mainbank,(150,200,150)),(WS,(210,190,140)),(WN,(200,180,150)),(E,(230,210,150)),(CR,(120,160,200))):
    for p in polys(g):
      d.polygon(t(p.exterior.coords),fill=c,outline=(60,30,0))
      for r in p.interiors: d.polygon(t(r.coords),fill=(240,230,200),outline=(60,30,0))
  im.save('scratch/a.png')
