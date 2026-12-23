import re,sys
from shapely.geometry import Polygon
from shapely import wkt
import subprocess
B='./'
amt=float(sys.argv[1])
fl=wkt.loads(re.search(r"MULTI.*|POLY.*",subprocess.run([B+'mgpy','svgq.py','floor','L0'],capture_output=True,text=True).stdout).group(0))
p=B+'out/decor.svg'; s=open(B+'scratch/decor.before.svg').read()
m=re.search(r'(id="water.sea"[^>]* d=")M([^"]*)Z"',s)
w=Polygon([tuple(map(float,q.split(','))) for q in m.group(2).replace('L',' ').split()])
# close the 1-3 px slivers between sea and floor edge, and tuck `amt` px under the wall's stroke
near=w.buffer(4).intersection(fl.buffer(4))           # the band both reach
w2=w.union(near.intersection(fl.buffer(4).difference(fl.buffer(-amt) if amt else fl)).buffer(0.3)).buffer(0)
w2=max(getattr(w2,'geoms',[w2]),key=lambda g:g.area)
pts=list(Polygon(w2.exterior).simplify(0.4).exterior.coords)[:-1]
s=s[:m.start()]+m.group(1)+'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z"'+s[m.end():]
open(p,'w').write(s); print(len(pts))
