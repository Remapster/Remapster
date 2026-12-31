import sys;sys.path.insert(0,'.')
import runpy,shapely,shapely.ops as so,shapely.geometry.base as b
from shapely import make_valid
def w(n):
    o=getattr(b.BaseGeometry,n)
    def f(s,x,*a,**k):
        try: return o(s,x,*a,**k)
        except shapely.errors.GEOSException: return o(s.buffer(0),x.buffer(0) if hasattr(x,'buffer') else x,*a,**k)
    setattr(b.BaseGeometry,n,f)
for n in('intersection','union','difference','symmetric_difference','__sub__','__and__','__or__'): w(n)
import numpy as np
ua=shapely.union_all
def vu(g,*a,**k):
    try: return ua(g,*a,**k)
    except shapely.errors.GEOSException: return ua(shapely.buffer(shapely.make_valid(np.asarray(g,dtype=object)),0),*a,**k)
shapely.union_all=vu
sys.argv=['measure.py','drops','0','0','2048','2048','--trim','all','--drawing']
runpy.run_path('measure.py',run_name='__main__')
