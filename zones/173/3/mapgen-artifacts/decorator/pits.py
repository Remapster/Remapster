import re,sys
from shapely.geometry import Polygon
t=open('out/decor.svg').read()
src=open('scratch/draw.py').read()
for i in '1234':
  d=re.search(r"'pit-%s','([^']*)'"%i,src)[1]
  p=Polygon([tuple(map(float,a)) for a in re.findall(r'(\d+),(\d+)',d)]).buffer(-float(sys.argv[1]),join_style=2)
  s='M'+' L'.join('%.1f,%.1f'%c for c in p.exterior.coords[:-1])+' Z'
  t=re.sub(r'<path id="pit-%s".*?/>'%i,'<path id="pit-%s" class="rm-f-ink_deco" data-layer="landmarks" d="%s"/>'%(i,s),t)
open('out/decor.svg','w').write(t)
