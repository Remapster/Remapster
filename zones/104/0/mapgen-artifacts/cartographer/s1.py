import sys;sys.path.insert(0,'scratch');from ov import ov
import shapely
R=shapely.from_wkt(open('scratch/R.wkt').read())
R=shapely.Polygon(R.exterior,[i for i in R.interiors if shapely.Polygon(i).area>100])
S=R.simplify(1.3)
print(len(S.exterior.coords),sum(len(i.coords) for i in S.interiors))
open('scratch/S.wkt','w').write(S.wkt)
for n,b in dict(a=(600,540,1000,900),b=(980,520,1360,900),c=(1240,520,1660,920),d=(416,1040,840,1440),e=(820,940,1220,1320),f=(820,1290,1100,1620),g=(1160,960,1540,1320),h=(1160,1280,1480,1520)).items(): ov(S,b,3,f'scratch/s1{n}.png')
