import sys,os,json;sys.path.insert(0,os.getcwd())
import numpy as np, measure as M
from shapely.geometry import shape,box
def grid(x0,y0,x1,y1,s=1):
    f,k,o=M.heights('L0',x0,y0,x1,y1); print('shape',f.shape,'k',k,'o',o)
    st=max(1,int(round(k*s)))
    for r in range(0,f.shape[0],st): print(round(o[1]+r/k,1),' '.join('  . ' if not np.isfinite(v) else '%4.1f'%v for v in f[r,::st]))
for b in [(1090,1054,1114,1074),(1164,1070,1194,1082),(650,876,676,890)]: print(b); grid(*b)
for n in('barriers','stops'):
    for f in json.load(open(n+'.geojson'))['features']:
        g=shape(f['geometry'])
        for b in [(1090,1054,1114,1074),(1164,1070,1194,1082),(652,877,674,888)]:
            if g.intersects(box(*b)): print(n,b,f['properties'],[round(v) for v in g.bounds])
