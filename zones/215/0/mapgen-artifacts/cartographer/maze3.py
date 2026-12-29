import sys;sys.path.insert(0,'scratch')
import maze2 as M
from lib import *
do,seg=M.do,M.seg
# plants at the hill's foot, no rock: back to the hill's edge
do(*seg('wall-571',(1241.,1121.),(1228.,1093.),[(1241,1115),(1244,1108),(1243,1104),(1242,1100),(1245,1098),(1244,1092)]))
do(*seg('wall-571',(1236.,1212.),(1264.,1213.),[(1239,1209),(1246,1208),(1255,1208),(1258,1210)]))
do(*seg('wall-518',(1397.,1180.),(1415.,1177.),[(1401,1178),(1405,1176)]))
do(*seg('wall-568',(1209.,1150.),(1209.,1136.),[(1205,1147),(1206,1142)]))
# the rock on the west of the hill's north tip
do(*seg('wall-712',(1235.,1221.),(1232.,1226.),[(1229,1218),(1226,1219),(1224,1222),(1225,1226),(1228,1228)]))
F=M.F
for i in('wall-570','wall-524'):F=F.difference(shapely.Polygon(M.E[i]['subs'][0][0]))
F=F.buffer(0)
if F.geom_type!='Polygon':
    print('parts',[(round(g.area,1),g.bounds) for g in F.geoms]);F=max(F.geoms,key=lambda g:g.area)
d=' '.join('M'+' L'.join('%g,%g'%(round(x,1),round(y,1)) for x,y in list(r.coords)[:-1])+' Z' for r in [F.exterior,*F.interiors] if shapely.Polygon(r).area>.05)
s,n=re.subn(r'(<path id="floor-200" [^>]* d=")[^"]*',lambda m:m.group(1)+d,M.s);assert n==1
open(SVG,'w').write(s)
