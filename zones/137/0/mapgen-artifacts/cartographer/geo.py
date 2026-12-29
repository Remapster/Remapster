import json,sys,os
sys.path.insert(0,os.getcwd())
import numpy as np, shapely
from shapely.geometry import shape,box,Polygon,LineString
from scipy import ndimage as nd
import measure as M
W=shapely.union_all([shape(f['geometry']) for f in json.load(open('walkable.geojson'))['features']])
f,k,o=M.heights('field',440,620,1500,1380)
def poly(m): return M.mask_polygon(m,k,o)
def ctx():
    # tile mask far from the walkable floor
    have=np.isfinite(f)
    lab,n=nd.label(have)
    return have,lab
