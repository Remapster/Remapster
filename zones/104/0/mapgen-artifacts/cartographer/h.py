import sys;sys.path.insert(0,'.')
import measure as M, numpy as np
r=M.heights('forest',1340,820,1440,900)
print(type(r), [getattr(x,'shape',x) for x in r] if isinstance(r,tuple) else r.shape)
