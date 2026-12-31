import re,subprocess,sys
from shapely.geometry import Polygon
o=subprocess.run([ './mgpy','measure.py','outline','380','440','1680','1610','--at','1024','1000','--tol','0.25'],capture_output=True,text=True).stdout
d=re.search(r'd="M([^"Z]*)Z',o).group(1)
p=Polygon([tuple(map(float,q.split(','))) for q in d.replace('L',' ').split()]).buffer(0)
# fringe off (opening), nooks shut (closing), then few points
r=p.buffer(-9).buffer(9).buffer(9).buffer(-9)
if r.geom_type!='Polygon': r=max(r.geoms,key=lambda g:g.area)
s=Polygon(r.exterior).simplify(4.0)
pts=[(round(x),round(y)) for x,y in s.exterior.coords[:-1]]
q=Polygon(pts); print(len(pts),p.area/64,q.area/64,q.is_valid,q.hausdorff_distance(p))
D='M'+' L'.join(f'{x},{y}' for x,y in pts)+' Z'
t=open('out/drawing.svg').read()
t=re.sub(r'<g id="island".*?</g>\n','',t,flags=re.S)
g=f'''<g id="island" data-name="Island">
<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{D}"/>
<path id="ledge-1" class="rm-s-wall" data-layer="walls" d="{D}"/>
</g>
'''
open('out/drawing.svg','w').write(t.replace('</svg>',g+'</svg>'))
