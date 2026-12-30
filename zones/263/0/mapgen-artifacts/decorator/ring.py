import re,sys
from shapely.geometry import Polygon,LineString
d=float(sys.argv[1])
outer=[(656,1160),(656,1133),(650,1120),(635,1116),(608,1117),(597,1121),(592,1132),(592,1164),(599,1177),(610,1179),(636,1179)]
l=LineString(outer).parallel_offset(d,'right',join_style=2)
c=list(l.coords)
if c[0][1]<1150 or c[0][0]<640: c=c[::-1]
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
new=' L'.join(f(x)+','+f(y) for x,y in c)
p='out/decor.svg';s=open(p).read()
s,n=re.subn(r'(id="arena-roots" [^>]*? d=")M.*? L632,1171 ',lambda m:m[1]+'M'+new+' L632,1171 ',s);assert n==1
open(p,'w').write(s);print(new)
