import sys;sys.path.insert(0,'.')
import measure as m,numpy as np
f,k,o=m.heights('islands',1000,1020,1230,1170)
def g(u,v): return f[int((v-o[1])*k),int((u-o[0])*k)]
print('cols x, rows y');xs=range(1020,1092,4)
print('     ',*['%5d'%x for x in xs])
for y in range(1030,1066,3): print(y,*['%5.1f'%g(x,y) for x in xs])
xs=range(1168,1216,3);print('     ',*['%5d'%x for x in xs])
for y in range(1080,1162,5): print(y,*['%5.1f'%g(x,y) for x in xs])
