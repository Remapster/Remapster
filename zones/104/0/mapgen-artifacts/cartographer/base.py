import sys,json;sys.path.insert(0,'.')
import numpy as np, measure as M
from scipy import ndimage as nd
r=M.heights('forest',400,440,1680,1660)
print(type(r),[getattr(x,'shape',x) for x in r] if isinstance(r,tuple) else r.shape)
