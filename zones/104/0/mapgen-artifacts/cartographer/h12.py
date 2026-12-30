import sys;sys.path.insert(0,'.')
import measure as M, numpy as np
from scipy import ndimage as nd
r,s,o=M.heights('L0',970,1465,1030,1510);r=np.array(r,float);n=np.isnan(r)
f=r[tuple(nd.distance_transform_edt(n,return_distances=False,return_indices=True))]
for x in range(981,1022,2):
    c=f[:,int((x-970)*4)];a=int(12*4);d=np.abs(np.diff(c[a:a+80:1]));k=d.argmax()+a;print(x,1465+k/4,round(c[k],1),round(c[k+1],1))
