import sys; sys.path[:0]=['.','scratch']
import numpy as np, measure
from scipy import ndimage as nd
X0,Y0,X1,Y1=320,480,1760,1888
h,k,o=measure.heights('L0',X0,Y0,X1,Y1); h=np.array(h,float); print(h.shape,k,o)
ok=np.isfinite(h)
hi=nd.maximum_filter(np.where(ok,h,-99),3); lo=nd.minimum_filter(np.where(ok,h,999),3)
rng=np.where(ok,hi-lo,0)
np.savez_compressed('scratch/base.npz',h=h,ok=ok,rng=rng)
