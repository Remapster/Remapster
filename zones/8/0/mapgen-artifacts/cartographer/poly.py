import numpy as np,shapely
from scipy import ndimage as nd
import sys; sys.path.insert(0,'.')
import measure
f=np.load('scratch/f.npy')
f=nd.binary_dilation(f,iterations=1)
P=measure.mask_polygon(f,1,(440,560))
P=P.buffer(-3,join_style=1).buffer(3)            # cut spits
P=max(P.geoms,key=lambda g:g.area) if P.geom_type!='Polygon' else P
P=P.buffer(3).buffer(-3)
P=P.simplify(2.2)
print('EXT',' '.join(f'{x:.0f},{y:.0f}' for x,y in P.exterior.coords))
for r in P.interiors:
    q=shapely.Polygon(r)
    if q.area>40: print('HOLE',round(q.area),' '.join(f'{x:.0f},{y:.0f}' for x,y in r.coords))
