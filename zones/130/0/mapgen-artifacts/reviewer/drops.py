import sys,os,runpy
sys.path.insert(0,os.getcwd())
import shapely
_u=shapely.union_all
def u(g,**k):
    try: return _u(g,**k)
    except shapely.errors.GEOSException:
        import numpy as np
        return _u(shapely.make_valid(np.asarray(g,dtype=object)),**k)
shapely.union_all=u
sys.argv=['measure.py']+sys.argv[1:]
runpy.run_path('measure.py',run_name='__main__')
