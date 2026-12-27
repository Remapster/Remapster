"""Builds out/drawing.svg: ground from the reef trim's heights, wrecks, bridges and passages by hand."""
import sys,json,re,shapely,numpy as np
sys.path.insert(0,'.')
import measure as M
from shapely.geometry import shape,Polygon,MultiPolygon,LineString,Point,box
from shapely.ops import linemerge,unary_union
B=(464,480,1424,1600)
f,k,o=M.heights('reef',*B); off=np.zeros(f.shape,bool)
for w,m in M.not_floor('reef',f,k,o): off|=m
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon' and p.area>0]
lines=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type in('LineString','LinearRing') and p.length>0]
W=unary_union([shape(q['geometry']).buffer(0) for q in json.load(open('walkable.geojson'))['features']])
Wo=W.buffer(1.5).buffer(-3.7).buffer(2.2)
def smooth(g,a=2.2,b=1.2): return g.buffer(-a).buffer(a+b).buffer(-b)
def mask(m): return M.mask_polygon(m,k,o).buffer(0)
F=np.nan_to_num(f,nan=-99)
# ---- by hand
HULL1=Polygon([(681,826),(632,875),(626,885),(627,891),(632,899),(641,904),(651,903),(657,899),(708,848),(711,841),(708,833),(702,825),(695,822),(687,822)])
HULL2=Polygon([(877,1013),(821,1069),(818,1075),(819,1084),(824,1091),(831,1095),(840,1095),(846,1091),(897,1039),(900,1034),(900,1025),(894,1017),(885,1012)])
HULL3=Polygon([(1183,1041),(1225,1066),(1233,1074),(1234,1080),(1225,1097),(1214,1096),(1209,1094),(1184,1079),(1168,1071),(1170,1058),(1178,1044)])
RAILS=[[(626,889),(652,864)],[(643,902),(667,879)],[(670,846),(685,830),(695,830),(702,825)],[(684,861),(700,845),(700,842)],
 [(886,1012),(860,1038)],[(901,1027),(874,1053)],[(843,1055),(827,1071),(827,1081),(825,1088)],[(857,1071),(842,1086)],
 [(1204,1063),(1229,1079)],[(1193,1074),(1225,1092)]]
# name: centre line, width, trim of the cut at each end, layer
BARS={'b1':([(701,839),(716,839)],6,3,'L0'),'b2':([(757,842),(765,835),(779,825)],7,5,'L0'),'b3':([(638,899),(635,911)],8,1,'L0'),
'b4':([(756,980),(771,981),(785,980)],7,5,'L0'),'b5':([(815,999),(830,997),(845,999)],7,5,'L0'),'b6':([(889,971),(895,962),(907,952)],7,5,'L0'),
'b7':([(889,1016),(897,1005)],9,1,'L0'),'b8':([(907,1006),(919,1020)],7,4,'L0'),'b9':([(836,1085),(827,1098)],6,1,'L0'),
'b10':([(894,843),(898,832),(909,820)],7,5,'L1'),'b11':([(974,1000),(970,1016),(975,1030)],7,6,'L0'),'b12':([(942,1058),(957,1057),(972,1063)],7,6,'L1'),
'b13':([(1015,1076),(1023,1087),(1036,1094)],7,5,'L0'),'b14':([(1046,1136),(1046,1150),(1051,1163)],6,6,'L0'),'b15':([(1177,1068),(1177,1085)],6,2,'L0'),
'b16':([(889,1172),(904,1169),(919,1172)],7,7,'L0'),'b17':([(687,1239),(703,1239),(715,1233)],7,7,'L0'),'b18':([(1076,1274),(1085,1279),(1096,1291)],7,6,'L0'),
'b19':([(1378,1390),(1376,1404),(1379,1419)],7,6,'L1'),'b20':([(496,1312),(506,1322),(518,1327)],7,5,'L0'),'b21':([(533,1336),(540,1346),(554,1354)],7,6,'L0'),
'b22':([(1225,1083),(1249,1084)],8,0,'L0'),'foot':([(896,1260),(896,1301)],8,None,'L1')}
flat=lambda l,w:LineString(l).buffer(w/2,cap_style='flat',join_style='mitre')
def rnd(g): return shapely.set_precision(g,1)
bar={n:rnd(flat(c,w)) for n,(c,w,t,l) in BARS.items()}
hulls=unary_union([HULL1,HULL2,HULL3])
def cuts(n):
    c,w,t,_=BARS[n]
    if t is None: return Polygon()
    c=LineString(c); return shapely.ops.substring(c,t,c.length-t).buffer(w/2+5,cap_style='flat')
cutall=unary_union([cuts(n) for n in BARS]+[HULL1.buffer(2.5),HULL2.buffer(2.5),HULL3,LineString([(961,724),(959.5,736),(959.5,748)]).buffer(3.2)])
JUNK=unary_union([box(853,697,868,729),box(876,727,897,748),box(1015,772,1026,818),box(951,1200,971,1216),box(955,1216,985,1240)])
KEEPHIGH=[box(1160,680,1225,775),box(815,1212,908,1330),box(874,1280,965,1346),box(640,1340,715,1405),box(1040,520,1130,625),box(900,590,960,640),box(806,640,912,690)]
hi=(F>11.5)
g0=mask((F>0.15)&~off)
fill=W.intersection(unary_union([box(1222,1225,1275,1350)]))
high=smooth(mask(hi),1.5,1.5).difference(unary_union(KEEPHIGH))
high=unary_union([p for p in polys(high) if p.area>45])
if __name__=='__main__': print('caps',[(round(p.area),*[round(v) for v in p.bounds]) for p in polys(high)])
ROCKSEEDS=[(572,1288),(948,832),(1016,1160),(792,768),(595,1305),(1012,1200),(763,787)]
g1=smooth(unary_union([g0,fill]).difference(unary_union([cutall,JUNK,high])))
ground=[]
rocks=[]
for p in polys(g1):
    if p.area>300 and p.intersection(Wo).area/p.area>.3 and not any(Polygon(p.exterior).contains(Point(s)) and p.area<2500 for s in ROCKSEEDS):
        ground.append(Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>25]))
ground=rnd(unary_union(ground).simplify(0.9))
ground=unary_union([p for p in polys(ground.buffer(0)) if p.area>200]).difference(hulls)
# land nobody walks: the caps and the rocks in the sea
void=mask(~np.isfinite(f)|off); void=unary_union([p for p in polys(void) if p.area>300])
if __name__=='__main__':
    open('scratch/ground.wkt','w').write(ground.wkt); open('scratch/high.wkt','w').write(high.wkt)
    allsea=smooth(g0.difference(ground.buffer(1.5)).difference(cutall),2,1)
    left=[p for p in polys(allsea) if p.area>150]
    print('left',[(round(p.area),*[round(v) for v in p.bounds],round(p.intersection(Wo).area/p.area,2)) for p in left])
    open('scratch/left.wkt','w').write(MultiPolygon(left).wkt)
