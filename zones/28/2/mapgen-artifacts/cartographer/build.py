import re
from shapely.geometry import box,Polygon
from shapely.ops import unary_union
P='out/drawing.svg'
src=open(P).read(); head=src[:src.index('</defs>')+7]
A={}; order=[('north-ways','North ways'),('north-halls','North halls'),('inner-ways','Inner ways'),('store-room','Store room'),('inner-hall','Inner hall'),('east-ways','East ways'),('north-crossing','North crossing'),('south-crossing','South crossing'),('great-hall','Great hall'),('south-ways','South ways'),('south-halls','South halls')]
for k,_ in order:A[k]=[]
n=[400];f=[0]
def pts(s): return 'M'+' L'.join(s.split())
def wall(a,s,id=None,un=False,layer='walls',extra='',close=False):
    if not id: n[0]+=1; id='wall-%d'%n[0]
    A[a].append(f'<path id="{id}" class="rm-s-wall_built" data-layer="{layer}"{" data-unreached=%s1%s"%(chr(34),chr(34)) if un else ""}{extra} d="{pts(s)}{" Z" if close else ""}"/>')
def floor(a,boxes,layer='floor-L0',holes=(),poly=None):
    g=unary_union([box(*b) for b in boxes]+(poly or []))
    for h in holes: g=g.difference(box(*h))
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        f[0]+=1; q=q.simplify(0)
        d=' '.join('M'+' L'.join('%d,%d'%(x,y) for x,y in list(r.coords)[:-1])+' Z' for r in [q.exterior,*q.interiors])
        A[a].append(f'<path id="floor-{f[0]}" class="rm-f-floor_built" data-layer="{layer}" fill-rule="evenodd" d="{d}"/>')
pit=lambda y:[(1126,y,1146,y+20),(1158,y,1178,y+20),(1126,y+32,1146,y+52),(1158,y+32,1178,y+52)]
junc=lambda y:[(1126,y,1178,y+64),(1120,y+6,1184,y+58)]
# floors
floor('north-ways',[(627,819,653,896),(627,819,877,845),(851,787,877,845),(851,787,941,813),(915,787,941,845),(915,819,1120,845),(749,845,787,851),(1005,845,1043,851),(755,710,781,819),(883,710,909,787),(1011,710,1037,819)])
floor('north-ways',[(633,896,647,930)],'context')
for x in(723,851,979):
    floor('north-halls',[(x,595,x+90,710)]); floor('south-halls',[(x,1338,x+90,1453)])
floor('inner-ways',[(760,851,776,865),(755,865,781,964),(1016,851,1032,867),(1011,867,1037,1082),(883,947,1011,973),(883,947,909,1005),(848,979,909,1005)])
floor('store-room',[(733,964,848,1053)])
floor('inner-hall',[(979,1082,1069,1197)])
floor('east-ways',junc(800)+junc(1184)+[(1139,864,1165,1184),(1165,947,1390,973),(1165,1075,1390,1101),(1184,819,1293,845),(1184,1203,1293,1229),(1139,717,1165,800),(1139,1248,1165,1331)],holes=pit(806)+pit(1190))
floor('north-crossing',[(1139,691,1389,717),(1363,672,1389,717)])
floor('north-crossing',[(1267,723,1293,819)])
floor('north-crossing',[(1267,595,1293,685),(1267,595,1312,618)])
floor('north-crossing',[(1267,685,1293,723)],'floor-L1')
floor('south-crossing',[(1139,1331,1389,1357),(1363,1331,1389,1376)])
floor('south-crossing',[(1267,1229,1293,1325)])
floor('south-crossing',[(1267,1363,1293,1453),(1267,1427,1312,1453)])
floor('south-crossing',[(1267,1325,1293,1363)],'floor-L1')
gh=Polygon([(1390,935),(1442,935),(1442,948),(1542,948),(1567,973),(1567,1075),(1542,1100),(1442,1100),(1442,1113),(1390,1113)])
floor('great-hall',[],poly=[gh])
floor('south-ways',[(627,1152,653,1229),(627,1203,877,1229),(851,1203,877,1261),(851,1235,941,1261),(915,1203,941,1261),(915,1203,1120,1229),(755,1229,781,1338),(883,1261,909,1338),(1011,1229,1037,1338)])
floor('south-ways',[(633,1118,647,1152)],'context')
# walls
W=wall
W('north-ways','633,896 627,896 627,819 755,819 755,710','wall-tfa3be')
W('north-ways','781,710 781,819 851,819 851,787 883,787 883,710','wall-t52132')
W('north-ways','909,710 909,787 941,787 941,819 1011,819 1011,710','wall-t84477')
W('north-ways','1037,710 1037,819 1120,819 1120,806 1126,806 1126,800 1139,800 1139,691 1267,691','wall-t1ba05')
W('inner-ways','647,896 653,896 653,845 749,845 749,851 760,851 760,865 755,865 755,964','wall-t4d593')
W('inner-ways','848,979 883,979 883,947 1011,947 1011,867 1016,867 1016,851 1005,851 1005,845 915,845 915,813 877,813 877,845 787,845 787,851 776,851 776,865 781,865 781,964','wall-tc4f46')
W('inner-ways','1011,1082 1011,973 909,973 909,1005 848,1005','wall-tf4550')
W('inner-ways','1037,1082 1037,867 1032,867 1032,851 1043,851 1043,845 1120,845 1120,858 1126,858 1126,864 1139,864 1139,1184 1126,1184 1126,1190 1120,1190 1120,1203','wall-te7aa2')
for x,a,b in((723,'wall-t4ccc9','wall-t05603'),(851,'wall-t8dd56','wall-t1bf8d'),(979,'wall-t92615','wall-tf58ca')):
    W('north-halls',f'{x+37},710 {x},710 {x},595 {x+90},595 {x+90},710 {x+53},710',a)
    W('south-halls',f'{x+37},1338 {x},1338 {x},1453 {x+90},1453 {x+90},1338 {x+53},1338',b)
W('store-room','762,964 733,964 733,1053 848,1053 848,998')
W('store-room','774,964 848,964 848,986','wall-t65060')
W('store-room','778,983 787,983 787,1053','ledge-ta1ca6')
W('inner-hall','1016,1082 979,1082 979,1197 1069,1197 1069,1082 1032,1082','wall-t5fcc1')
W('east-ways','1267,717 1165,717 1165,800 1178,800 1178,806 1184,806 1184,819 1267,819','wall-t61316')
W('east-ways','1293,819 1293,845 1184,845 1184,858 1178,858 1178,864 1165,864 1165,947 1390,947','wall-t27fa1')
W('east-ways','1390,973 1165,973 1165,1075 1390,1075','wall-tccab3')
W('east-ways','1390,1101 1165,1101 1165,1184 1178,1184 1178,1190 1184,1190 1184,1203 1293,1203 1293,1357','wall-tb5a47')
W('east-ways','1165,1325 1165,1248 1178,1248 1178,1242 1184,1242 1184,1229 1267,1229 1267,1357','wall-tdc1f6')
for y in(806,1190):
    for a,b,c,d in pit(y): W('east-ways',f'{a},{b} {c},{b} {c},{d} {a},{d}',extra=' data-pit="1"',close=True)
N='north-crossing';S='south-crossing'
W(N,'1267,819 1267,595 1312,595','wall-t3203a',True)
W(N,'1293,819 1293,618 1312,618','wall-tc143d',True)
W(N,'1293,691 1363,691 1363,672',None,True)
W(N,'1293,717 1389,717 1389,672','wall-tccbeb',True)
W(N,'1267,691 1293,691',None,layer='walls-hidden')
W(N,'1267,717 1293,717',None,layer='walls-hidden')
W(S,'1267,1357 1267,1453 1312,1453','wall-t61a41',True)
W(S,'1293,1357 1293,1427 1312,1427',None,True)
W(S,'1165,1325 1165,1331 1267,1331','wall-t06dfe',True)
W(S,'1139,1325 1139,1357 1267,1357','wall-t07080',True)
W(S,'1293,1331 1389,1331 1389,1376','wall-t0c269',True)
W(S,'1293,1357 1363,1357 1363,1376',None,True)
W(S,'1267,1331 1293,1331',None,True,layer='walls-hidden')
W(S,'1267,1357 1293,1357',None,True,layer='walls-hidden')
W('great-hall','1390,952 1390,935 1442,935 1442,948 1542,948 1567,973 1567,1075 1542,1100 1442,1100 1442,1113 1390,1113 1390,1096','wall-t4ae7b')
W('great-hall','1390,968 1390,1080','wall-t4d03a')
W('great-hall','1530,980 1530,999 1524,1005 1524,1044 1530,1050 1530,1069','ledge-1')
W('great-hall','1530,948 1530,960','ledge-2')
W('great-hall','1530,1088 1530,1100','ledge-3')
W('south-ways','647,1152 653,1152 653,1203 877,1203 877,1235 915,1235 915,1203 1120,1203','wall-t154d8')
W('south-ways','633,1152 627,1152 627,1229 755,1229 755,1338','wall-t337fe')
W('south-ways','781,1338 781,1229 851,1229 851,1261 883,1261 883,1338','wall-tba3cf')
W('south-ways','909,1338 909,1261 941,1261 941,1229 1011,1229 1011,1338','wall-t50361')
W('south-ways','1037,1338 1037,1229 1120,1229 1120,1242 1126,1242 1126,1248 1139,1248 1139,1325','wall-t1433e')
out=head+'\n'
for k,nm in order: out+=f'<g id="{k}" data-name="{nm}">\n'+'\n'.join(A[k])+'\n</g>\n'
open(P,'w').write(out+'</svg>\n')
