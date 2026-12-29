import sys;sys.path.insert(0,'scratch')
from load import *
a,j=height();print(a.shape,a.dtype,j,[ (np.unique(a[...,c])[:5],np.unique(a[...,c])[-5:]) for c in range(a.shape[2] if a.ndim>2 else 1)])
import importlib
for m in ('shapely','skimage','scipy','cv2'):
    try: print(m,importlib.import_module(m).__version__)
    except Exception as e: print(e)
